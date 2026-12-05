#!/usr/bin/env python3
"""folder-guard: in kid mode, block file writes and deletes outside the project folder.

Covers the file tools (Write, Edit, MultiEdit, NotebookEdit) and shell commands
(Bash, PowerShell): rm/del/Remove-Item, mv/cp, mkdir/touch, Set-Content/Out-File,
sed -i, find -delete, and > redirects. Also protects the project's own .claude/
folder, so hooks and settings can't be switched off from inside a kid session.
"""

import re
import sys

import _common as c

FILE_TOOLS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
SHELL_TOOLS = {"Bash", "PowerShell"}

WRITE_COMMANDS = {
    # delete
    "rm", "rmdir", "unlink", "shred", "del", "erase", "rd", "remove-item", "ri",
    # move / copy / rename / link
    "mv", "move", "move-item", "mi", "cp", "copy", "copy-item", "cpi", "xcopy",
    "robocopy", "rename-item", "ren", "rni", "rename", "ln", "install", "rsync",
    # create / write
    "mkdir", "md", "new-item", "ni", "touch", "tee", "tee-object", "set-content",
    "sc", "add-content", "ac", "out-file", "clear-content", "clc", "truncate",
    "chmod", "chown", "chgrp", "attrib", "icacls", "takeown",
}
CMD_STYLE = {"del", "erase", "rd", "rmdir", "md", "mkdir", "xcopy", "robocopy", "copy",
             "move", "ren", "rename", "attrib", "icacls", "takeown"}


def protected_reason(path, project):
    if path is None:
        return "it uses a path the safety check can't work out"
    if not c.is_inside(path, project):
        return f"{path} is outside the project folder"
    if c.is_inside(path, project / ".claude"):
        return "the .claude settings folder is off limits in kid mode"
    return None


def deny_message(what, why, project):
    return (f"kid-coder folder-guard blocked {what}: {why}. Kid mode is on, so files may "
            f"only change inside {project}. Tell the kid kindly that you only work in "
            "their project folder, and suggest asking their grown-up.")


def check_file_tool(data, project):
    tool_input = data.get("tool_input") or {}
    raw = tool_input.get("file_path") or tool_input.get("notebook_path") or tool_input.get("path")
    if not raw:
        return None
    path = c.expand_path(str(raw), project, project)
    why = protected_reason(path, project)
    if why:
        return "deny", deny_message(f"{data.get('tool_name')} on {raw}", why, project)
    return None


def is_flag(arg, name):
    if arg.startswith("-"):
        return True
    # cmd.exe style switches: del /s /q, xcopy /e, icacls /grant
    return name in CMD_STYLE and re.fullmatch(r"/[A-Za-z?][A-Za-z]{0,5}", arg) is not None


def segment_targets(seg):
    """The words in a command that may name files it changes, or None if not a write."""
    args = [a for a in seg.args if a not in ("-", "--")]
    name = seg.name
    if name in WRITE_COMMANDS:
        return [a for a in args if not is_flag(a, name)]
    if name == "sed" and any(a.startswith("-i") or a == "--in-place" for a in seg.args):
        return [a for a in args if not a.startswith("-")]
    if name == "find" and any(a in ("-delete", "-exec", "-execdir", "-ok", "-okdir") for a in seg.args):
        paths = []
        for a in args:
            if a.startswith("-") or a in ("(", "!"):
                break
            paths.append(a)
        return paths or ["."]
    if name == "dd":
        return [a[3:] for a in args if a.startswith("of=")]
    if name == "git" and args[:1] == ["clean"]:
        return ["."]
    return None


def check_shell(data, project):
    command = (data.get("tool_input") or {}).get("command") or ""
    cwd = c.Path(data.get("cwd") or project)
    try:
        segs = list(c.segments(command))
    except c.Uninspectable as exc:
        return "deny", deny_message("a command", f"the command couldn't be read safely ({exc})", project)

    for seg in segs:
        if seg.name in c.CD_COMMANDS:
            target = next((a for a in seg.args if not a.startswith("-")), "~")
            new_cwd = c.expand_path(target, cwd, project)
            cwd = new_cwd if new_cwd is not None else c.Path("/unknown-folder")
            continue

        for target in seg.redirects:
            if c.is_null_device(target):
                continue
            why = protected_reason(c.expand_path(target, cwd, project), project)
            if why:
                return "deny", deny_message(f"writing to {target}", why, project)

        targets = segment_targets(seg)
        if targets is None:
            continue
        if seg.via_xargs:
            return "deny", deny_message(f"xargs {seg.name}", "the files come from another command "
                                        "and can't be checked", project)
        for target in targets:
            if c.is_null_device(target):
                continue
            why = protected_reason(c.expand_path(target, cwd, project), project)
            if why:
                return "deny", deny_message(f"'{seg.name} {target}'", why, project)
    return None


def check(data, project):
    tool = data.get("tool_name")
    if tool in FILE_TOOLS:
        return check_file_tool(data, project)
    if tool in SHELL_TOOLS:
        return check_shell(data, project)
    return None


if __name__ == "__main__":
    sys.exit(c.run_guard(check))
