#!/usr/bin/env python3
"""Create a new kid-coder project folder, ready for the kid layout.

Examples:
  python3 scripts/new_project.py quiz
  python3 scripts/new_project.py quiz --lang java --open
  python3 scripts/new_project.py my-page --lang web
  python3 scripts/new_project.py timer --lang python-window --where ~/kid-projects

Languages (--lang):
  python          Python in the terminal (default)
  python-window   Python with a window and buttons (tkinter)
  python-turtle   Python turtle drawings
  web             An HTML page (with CSS and JavaScript) for the browser
  javascript      JavaScript in the terminal (Node)
  java, csharp, cpp, go, rust, ruby, lua

Every project gets a .vscode folder for the kid layout in VS Code or Cursor:
big text, autosave, no AI autocomplete, and Ctrl+Shift+B to run. --open opens
the project in VS Code or Cursor straight away, with the starter file showing.

The folder is created inside --where (default: a 'kid-projects' folder in your
home folder). It never overwrites anything that already exists.
"""

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import setup_check  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = REPO_ROOT / "templates"
STARTERS = TEMPLATES / "starter-files"

# language -> the file the kid works in (other files in the starter folder are copied too)
LANGS = {
    "python": "main.py",
    "python-window": "main.py",
    "python-turtle": "main.py",
    "web": "index.html",
    "javascript": "main.js",
    "java": "Main.java",
    "csharp": "Program.cs",
    "cpp": "main.cpp",
    "go": "main.go",
    "rust": "main.rs",
    "ruby": "main.rb",
    "lua": "main.lua",
}
EDITORS = ("code", "cursor")
POWERSHELL = {"executable": "powershell.exe", "args": ["-NoProfile", "-Command"]}


def safe_folder_name(name):
    """Lowercase letters, digits and hyphens only, e.g. 'Space Zapper!' -> 'space-zapper'."""
    cleaned = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return cleaned[:40].strip("-")


def python_command():
    """The Python command that really works on this computer, for the run task."""
    found = setup_check.working_python_commands()
    if found:
        return found[0]
    return "python" if sys.platform == "win32" else "python3"


def compiled(compiler):
    """A shell task that builds main.<ext> and runs it, on every OS."""
    return {
        "type": "shell",
        "command": f"{compiler} && ./main",
        "windows": {"command": f"{compiler.replace('-o main', '-o main.exe')}; if ($?) {{ .\\main.exe }}",
                    "options": {"shell": POWERSHELL}},
    }


def run_task(lang, main_file, python_cmd):
    """A VS Code task bound to Ctrl+Shift+B (the default build task)."""
    if lang == "web":
        task = {"label": "Open my page", "type": "process", "command": "xdg-open", "args": [main_file],
                "windows": {"command": "cmd", "args": ["/c", "start", "", main_file]},
                "osx": {"command": "open", "args": [main_file]},
                "presentation": {"reveal": "never"}}
    else:
        simple = {
            "python": [python_cmd, main_file], "python-window": [python_cmd, main_file],
            "python-turtle": [python_cmd, main_file], "javascript": ["node", main_file],
            "java": ["java", main_file], "csharp": ["dotnet", "run"], "go": ["go", "run", main_file],
            "ruby": ["ruby", main_file], "lua": ["lua", main_file],
        }
        if lang in simple:
            cmd = simple[lang]
            task = {"type": "process", "command": cmd[0], "args": cmd[1:]}
        elif lang == "cpp":
            task = compiled("g++ main.cpp -o main")
        elif lang == "rust":
            task = compiled("rustc main.rs -o main")
        else:
            raise ValueError(f"No run task for {lang!r}")
        task = {"label": "Run my program", **task,
                "presentation": {"reveal": "always", "focus": True, "panel": "shared", "clear": True}}
    task["group"] = {"kind": "build", "isDefault": True}
    task["problemMatcher"] = []
    task.setdefault("options", {})["cwd"] = "${workspaceFolder}"
    return {"version": "2.0.0", "tasks": [task]}


def create_project(name, lang, where, python_cmd=None):
    """Create the project and return (folder, main_file_path). Raises ValueError on problems."""
    folder_name = safe_folder_name(name)
    if not folder_name:
        raise ValueError("Please use a project name with some letters or numbers in it.")
    if lang not in LANGS:
        raise ValueError(f"Unknown language {lang!r}. Choose: {', '.join(LANGS)}.")
    source_dir = STARTERS / lang
    main_name = LANGS[lang]
    if not (source_dir / main_name).is_file():
        raise ValueError(f"Starter file is missing: {source_dir / main_name}")

    where = Path(where).expanduser().resolve()
    folder = where / folder_name
    if folder.exists() and any(folder.iterdir()):
        raise ValueError(f"{folder} already exists and isn't empty. Pick another name.")

    folder.mkdir(parents=True, exist_ok=True)
    for f in source_dir.iterdir():
        if f.is_file():
            shutil.copyfile(f, folder / f.name)

    vscode = folder / ".vscode"
    vscode.mkdir()
    shutil.copyfile(TEMPLATES / "vscode" / "settings.json", vscode / "settings.json")
    tasks = run_task(lang, main_name, python_cmd or python_command())
    (vscode / "tasks.json").write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")
    return folder, folder / main_name


def open_in_editor(folder, main_file):
    """Open the project in VS Code or Cursor with the starter file showing."""
    for editor in EDITORS:
        exe = shutil.which(editor)
        if exe:
            subprocess.Popen([exe, "-n", str(folder), str(main_file)])
            return editor
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Create a kid-coder project folder, ready for the kid layout.")
    parser.add_argument("name", help="project name, e.g. quiz or homework-timer")
    parser.add_argument("--lang", choices=list(LANGS), default="python",
                        help="programming language (default: python)")
    parser.add_argument("--where", default=str(Path.home() / "kid-projects"),
                        help="folder to create the project in (default: ~/kid-projects)")
    parser.add_argument("--open", action="store_true",
                        help="open the project in VS Code or Cursor straight away")
    args = parser.parse_args(argv)

    try:
        folder, main_file = create_project(args.name, args.lang, args.where)
    except ValueError as exc:
        print("Could not create the project: " + str(exc))
        return 1

    print(f"Created {folder}")
    print(f"Starter file: {main_file.name} (plus a .vscode folder for the kid layout)")
    if not setup_check.language_installed(args.lang):
        print()
        print(f"Note: {args.lang} doesn't seem to be installed on this computer yet.")
        print("Install it before the session (scripts/setup_check.py shows where from);")
        print("the coach won't install languages in kid mode.")
    print()
    editor = open_in_editor(folder, main_file) if args.open else None
    if args.open and editor:
        print(f"Opened in {editor}. If it asks whether you trust this folder, choose Yes")
        print("(the run key needs it).")
    elif args.open:
        print("Couldn't find VS Code or Cursor ('code' / 'cursor' command). Open the")
        print("folder in your editor, or use your AI tool in a terminal there.")
    print()
    print("Next steps:")
    if not args.open:
        print(f"  1. Open this folder in VS Code or Cursor: {folder}")
        print("     (or rerun with --open)")
    print("  2. Open your AI coding agent's panel on the right and say:")
    print('     "Let\'s start a kid coding session."  (Claude Code plugin: /kid-coder:kid-start)')
    print("  3. Your kid types in the file on the left and presses Ctrl+Shift+B")
    print("     (Cmd+Shift+B on a Mac) to run it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
