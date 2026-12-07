#!/usr/bin/env python3
"""kid-coder setup check, for parents.

Checks whether this computer is ready for a kid-coder session:
  - which programming languages are installed (Python, JavaScript/Node, Java,
    C#, C++, Go, Rust, Ruby, Lua); kids can learn in any of them
  - Python 3 is new enough (the optional Claude Code hooks use it too)
  - tkinter (program windows) and turtle drawing are available
  - a screen is available to open windows on
  - which Python commands work (the kid-coder hooks need one)
  - whether the kid-coder hooks are installed for Codex (if Codex is here)

It only looks. It never installs or changes anything.

Run:  python3 scripts/setup_check.py      (Windows: python scripts\\setup_check.py)
"""

import os
import platform
import shutil
import subprocess
import sys

MIN_VERSION = (3, 8)

OK = "[ok]  "
WARN = "[!!]  "
INFO = "      "


def system_name():
    name = platform.system()
    return {"Darwin": "macOS"}.get(name, name)


def check_python():
    version = sys.version_info[:3]
    shown = ".".join(str(n) for n in version)
    if version[:2] >= MIN_VERSION:
        return True, [OK + f"Python {shown} is installed. Good!"]
    return False, [
        WARN + f"Python {shown} is too old. kid-coder needs Python 3.8 or newer.",
        INFO + "Fix: install the latest Python 3 from https://www.python.org/downloads/",
    ]


def tk_fix_lines():
    osname = system_name()
    if osname == "Windows":
        return [
            INFO + "Fix: run the Python installer from python.org again, choose 'Modify',",
            INFO + "     and tick 'tcl/tk and IDLE'.",
        ]
    if osname == "macOS":
        return [
            INFO + "Fix: install Python from https://www.python.org/downloads/ (it includes",
            INFO + "     the drawing window). Homebrew users can add 'python-tk'.",
        ]
    return [
        INFO + "Fix: install your system's Tk package for Python, for example:",
        INFO + "     Debian/Ubuntu: sudo apt install python3-tk",
        INFO + "     Fedora:        sudo dnf install python3-tkinter",
    ]


def check_turtle():
    lines = []
    try:
        import tkinter  # noqa: F401
    except ImportError:
        lines.append(WARN + "The window toolkit (tkinter) is missing, so window and turtle programs can't open.")
        lines.extend(tk_fix_lines())
        lines.append(INFO + "Until then, the kid can still make text games and stories,")
        lines.append(INFO + "or browser projects (HTML files).")
        return False, lines
    try:
        import turtle  # noqa: F401
    except ImportError:
        lines.append(WARN + "turtle is missing from this Python.")
        lines.extend(tk_fix_lines())
        return False, lines
    lines.append(OK + "Windows (tkinter) and turtle drawing are available.")
    return True, lines


def check_display():
    osname = system_name()
    if osname in ("Windows", "macOS"):
        return True, [OK + "A screen is available for program windows."]
    if os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"):
        return True, [OK + "A screen is available for program windows."]
    return False, [
        WARN + "No screen found (this looks like a remote or text-only session).",
        INFO + "Windows (tkinter, turtle) need a desktop. Use a computer with a screen,",
        INFO + "or stick to text and browser projects here.",
    ]


def working_python_commands():
    """Return the Python commands that actually run (not just exist).

    On Windows, 'python3' is often a Microsoft Store shortcut that exists
    but doesn't run Python, so we try each one.
    """
    found = []
    for cmd in ("python3", "python", "py"):
        if not shutil.which(cmd):
            continue
        try:
            result = subprocess.run(
                [cmd, "-c", "import sys; print(sys.version_info[0])"],
                capture_output=True, text=True, timeout=15,
            )
        except (OSError, subprocess.SubprocessError):
            continue
        if result.returncode == 0 and result.stdout.strip() == "3":
            found.append(cmd)
    return found


# Commands that prove a language is installed. The first that works wins.
LANGUAGES = {
    "javascript": ("JavaScript (Node)", [["node", "--version"]], "nodejs.org"),
    "java": ("Java", [["java", "-version"]], "adoptium.net (Temurin JDK)"),
    "csharp": ("C#", [["dotnet", "--version"]], "dotnet.microsoft.com (.NET SDK)"),
    "cpp": ("C++", [["g++", "--version"], ["clang++", "--version"]], "a C++ compiler (g++ or clang)"),
    "go": ("Go", [["go", "version"]], "go.dev/dl"),
    "rust": ("Rust", [["rustc", "--version"]], "rustup.rs"),
    "ruby": ("Ruby", [["ruby", "--version"]], "ruby-lang.org"),
    "lua": ("Lua", [["lua", "-v"], ["lua5.4", "-v"]], "lua.org"),
}


def command_works(cmd):
    if not shutil.which(cmd[0]):
        return False
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=20).returncode == 0
    except (OSError, subprocess.SubprocessError):
        return False


def language_installed(lang):
    """True if the language (a key of LANGUAGES, or python/web) can run here."""
    if lang.startswith("python"):
        return bool(working_python_commands())
    if lang == "web":
        return True
    _, commands, _ = LANGUAGES[lang]
    return any(command_works(c) for c in commands)


def check_languages():
    ready = ["Python"] if working_python_commands() else []
    missing = []
    for key, (label, _, source) in LANGUAGES.items():
        if language_installed(key):
            ready.append(label)
        else:
            missing.append(f"{label} ({source})")
    lines = [OK + "Languages ready here: " + (", ".join(ready) if ready else "none yet"),
             INFO + "Web pages (HTML, CSS, JavaScript) work in any browser with nothing to install."]
    if missing:
        lines.append(INFO + "Not installed yet (and where to get them):")
        for m in missing:
            lines.append(INFO + "  - " + m)
    return True, lines


def check_codex_hooks():
    """If Codex is installed, say whether the kid-coder hooks are set up for it."""
    if not shutil.which("codex"):
        return True, []
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import codex_hooks
    if codex_hooks.installed(codex_hooks.codex_home()):
        return True, [OK + "Codex: the kid-coder hooks are installed."]
    return True, [INFO + "Codex: to add the kid-coder hooks, run  scripts/codex_hooks.py install"]


def check_commands():
    cmds = working_python_commands()
    if cmds:
        run = cmds[0]
        return True, [
            OK + "These commands start Python 3: " + ", ".join(cmds),
            INFO + f"Python programs run with:  {run} main.py",
        ]
    return False, [
        WARN + "No 'python3', 'python' or 'py' command works in the terminal.",
        INFO + "Fix: reinstall Python from python.org and tick 'Add python.exe to PATH'",
        INFO + "     (Windows), then open a new terminal.",
        INFO + "The optional Claude Code safety hooks also need this command.",
    ]


def main():
    print("kid-coder setup check")
    print("=====================")
    print(f"Computer: {system_name()} {platform.release()}")
    print()

    for line in check_languages()[1]:
        print(line)
    print()

    for line in check_codex_hooks()[1]:
        print(line)

    results = [check_python(), check_turtle(), check_display(), check_commands()]
    for _, lines in results:
        for line in lines:
            print(line)
    print()

    python_ok, turtle_ok, display_ok, commands_ok = (r[0] for r in results)
    if python_ok and turtle_ok and display_ok and commands_ok:
        print("All set! Your computer is ready for kid-coder.")
        return 0
    if python_ok and commands_ok:
        print("Mostly ready: terminal and browser projects work. See the [!!] lines for windows.")
        return 1
    print("Python isn't ready (see [!!] above). Browser projects and any language listed above still work.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
