#!/usr/bin/env python3
"""Install the kid-coder hooks for OpenAI Codex (the same hooks Claude Code's plugin uses).

The kid-setup skill runs this for you. By hand, from this folder:

  python3 codex_hooks.py install      # add them to ~/.codex/hooks.json
  python3 codex_hooks.py status       # show whether they're installed
  python3 codex_hooks.py uninstall    # remove them again

The hooks only act while a `.kid-mode` file exists in the project folder, so
they don't change anything in your normal Codex sessions. Other hooks already
in hooks.json are kept. Codex asks you to review and trust new hooks the first
time; approve the three kid-coder ones.

Uses $CODEX_HOME if set (default ~/.codex). Standard library only.
"""

import argparse
import json
import os
import sys
from pathlib import Path

HOOKS_DIR = Path(__file__).resolve().parent
SHELL_AND_EDIT_TOOLS = "Bash|apply_patch|Edit|Write|shell|exec_command|local_shell|unified_exec"
HOOKS = (
    # (event, matcher or None, script)
    ("SessionStart", None, "session_resume.py"),
    ("UserPromptSubmit", None, "kid_mode_reminder.py"),
    ("PreToolUse", SHELL_AND_EDIT_TOOLS, "folder_guard.py"),
)


def codex_home(override=None):
    return Path(override or os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()


def shell_safe(path):
    """A path that works unquoted in sh, cmd and PowerShell when possible."""
    text = str(Path(path)).replace("\\", "/")
    if " " not in text:
        return text
    if os.name == "nt":
        try:  # Windows 8.3 short names have no spaces
            import ctypes
            buf = ctypes.create_unicode_buffer(1024)
            if ctypes.windll.kernel32.GetShortPathNameW(str(path), buf, 1024):
                short = buf.value.replace("\\", "/")
                if " " not in short:
                    return short
        except (AttributeError, OSError):
            pass
    return f'"{text}"'


def hook_command(script):
    return f"{shell_safe(sys.executable)} {shell_safe(HOOKS_DIR / script)}"


def is_ours(hook):
    command = hook.get("command", "").replace("\\", "/").lower()
    return any(script in command for _, _, script in HOOKS) and "kid" in command


def load(path):
    if not path.is_file():
        return {"hooks": {}}
    data = json.loads(path.read_text(encoding="utf-8") or "{}")
    data.setdefault("hooks", {})
    return data


def remove_ours(data):
    for event, groups in list(data["hooks"].items()):
        kept = []
        for group in groups:
            group["hooks"] = [h for h in group.get("hooks", []) if not is_ours(h)]
            if group["hooks"]:
                kept.append(group)
        if kept:
            data["hooks"][event] = kept
        else:
            del data["hooks"][event]
    return data


def install(home):
    path = home / "hooks.json"
    data = remove_ours(load(path))
    for event, matcher, script in HOOKS:
        group = {"hooks": [{"type": "command", "command": hook_command(script), "timeout": 30}]}
        if matcher:
            group = {"matcher": matcher, **group}
        data["hooks"].setdefault(event, []).append(group)
    home.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path


def uninstall(home):
    path = home / "hooks.json"
    if not path.is_file():
        return path, False
    data = remove_ours(load(path))
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return path, True


def installed(home):
    path = home / "hooks.json"
    if not path.is_file():
        return []
    data = load(path)
    found = []
    for event, groups in data["hooks"].items():
        for group in groups:
            for hook in group.get("hooks", []):
                if is_ours(hook):
                    found.append(event)
    return found


def toml_hooks_warning(home):
    config = home / "config.toml"
    try:
        text = config.read_text(encoding="utf-8")
    except OSError:
        return None
    if "[hooks" in text:
        return (f"Note: {config} also declares hooks. Codex prefers one format per folder, "
                "so it may warn about having both.")
    return None


def main(argv=None):
    parser = argparse.ArgumentParser(description="Install the kid-coder hooks for OpenAI Codex.")
    parser.add_argument("action", choices=["install", "uninstall", "status"])
    parser.add_argument("--codex-home", help="Codex home folder (default: $CODEX_HOME or ~/.codex)")
    args = parser.parse_args(argv)
    home = codex_home(args.codex_home)

    if args.action == "install":
        path = install(home)
        print(f"Installed the kid-coder hooks in {path}")
        print("They only act while a .kid-mode file is in the project folder.")
        print("Next: start Codex. When it asks you to review the new hooks, trust the")
        print("three kid-coder ones (folder guard, kid-mode reminder, session resume).")
        warning = toml_hooks_warning(home)
        if warning:
            print(warning)
    elif args.action == "uninstall":
        path, existed = uninstall(home)
        print(f"Removed the kid-coder hooks from {path}" if existed else "Nothing to remove.")
    else:
        events = installed(home)
        if events:
            print("kid-coder hooks installed for Codex: " + ", ".join(sorted(set(events))))
        else:
            print("kid-coder hooks are not installed for Codex. Run: codex_hooks.py install")
    return 0


if __name__ == "__main__":
    sys.exit(main())
