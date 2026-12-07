#!/usr/bin/env python3
"""Create a new kid-coder project folder, ready for the kid layout.

Examples:
  python3 scripts/new_project.py quiz
  python3 scripts/new_project.py homework-timer --kind window --open
  python3 scripts/new_project.py my-page --kind web --where ~/kid-projects

Kinds:
  python   Python in the terminal (default): quizzes, calculators, stories
  window   A Python window with buttons (tkinter): timers, to-do lists, apps
  web      An HTML page for the browser: web pages, clickers, page quizzes
  turtle   Python turtle drawings and patterns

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

REPO_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = REPO_ROOT / "templates"
STARTERS = TEMPLATES / "starter-files"

KINDS = {
    "python": "main.py",
    "window": "main.py",
    "web": "index.html",
    "turtle": "main.py",
}
EDITORS = ("code", "cursor")


def safe_folder_name(name):
    """Lowercase letters, digits and hyphens only, e.g. 'Space Zapper!' -> 'space-zapper'."""
    cleaned = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return cleaned[:40].strip("-")


def python_command():
    """The Python command that really works on this computer, for the run task."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from setup_check import working_python_commands
    found = working_python_commands()
    if found:
        return found[0]
    return "python" if sys.platform == "win32" else "python3"


def run_task(kind, main_file, python_cmd):
    """A VS Code task bound to Ctrl+Shift+B (the default build task)."""
    group = {"kind": "build", "isDefault": True}
    if kind == "web":
        task = {
            "label": "Open my page",
            "type": "process",
            "command": "xdg-open",
            "args": [main_file],
            "windows": {"command": "cmd", "args": ["/c", "start", "", main_file]},
            "osx": {"command": "open", "args": [main_file]},
            "group": group,
            "presentation": {"reveal": "never"},
            "problemMatcher": [],
        }
    else:
        task = {
            "label": "Run my program",
            "type": "process",
            "command": python_cmd,
            "args": [main_file],
            "group": group,
            "presentation": {"reveal": "always", "focus": True, "panel": "shared", "clear": True},
            "problemMatcher": [],
        }
    task["options"] = {"cwd": "${workspaceFolder}"}
    return {"version": "2.0.0", "tasks": [task]}


def create_project(name, kind, where, python_cmd=None):
    """Create the project and return (folder, starter_path). Raises ValueError on problems."""
    folder_name = safe_folder_name(name)
    if not folder_name:
        raise ValueError("Please use a project name with some letters or numbers in it.")
    if kind not in KINDS:
        raise ValueError(f"Unknown kind {kind!r}. Choose: {', '.join(KINDS)}.")
    starter_name = KINDS[kind]
    source = STARTERS / kind / starter_name
    if not source.is_file():
        raise ValueError(f"Starter file is missing: {source}")

    where = Path(where).expanduser().resolve()
    folder = where / folder_name
    if folder.exists() and any(folder.iterdir()):
        raise ValueError(f"{folder} already exists and isn't empty. Pick another name.")

    folder.mkdir(parents=True, exist_ok=True)
    target = folder / starter_name
    shutil.copyfile(source, target)

    vscode = folder / ".vscode"
    vscode.mkdir()
    shutil.copyfile(TEMPLATES / "vscode" / "settings.json", vscode / "settings.json")
    tasks = run_task(kind, starter_name, python_cmd or python_command())
    (vscode / "tasks.json").write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8")
    return folder, target


def open_in_editor(folder, starter):
    """Open the project in VS Code or Cursor with the starter file showing."""
    for editor in EDITORS:
        exe = shutil.which(editor)
        if exe:
            subprocess.Popen([exe, "-n", str(folder), str(starter)])
            return editor
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Create a kid-coder project folder, ready for the kid layout.")
    parser.add_argument("name", help="project name, e.g. quiz or homework-timer")
    parser.add_argument("--kind", choices=list(KINDS), default="python",
                        help="python (default), window, web or turtle")
    parser.add_argument("--where", default=str(Path.home() / "kid-projects"),
                        help="folder to create the project in (default: ~/kid-projects)")
    parser.add_argument("--open", action="store_true",
                        help="open the project in VS Code or Cursor straight away")
    args = parser.parse_args(argv)

    try:
        folder, starter = create_project(args.name, args.kind, args.where)
    except ValueError as exc:
        print("Could not create the project: " + str(exc))
        return 1

    print(f"Created {folder}")
    print(f"Starter file: {starter.name} (plus a .vscode folder for the kid layout)")
    print()
    editor = open_in_editor(folder, starter) if args.open else None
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
