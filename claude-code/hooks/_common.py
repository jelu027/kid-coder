"""Shared helpers for the kid-coder Claude Code hooks. Standard library only.

Every hook reads one JSON object from stdin (see the Claude Code hooks docs),
does nothing unless kid mode is on (a `.kid-mode` file in the project folder),
and answers with JSON on stdout.

The shell parsing here is deliberately simple and conservative: when a
command can't be understood, the guards block it. The skill instructions
still carry every safety rule, so these hooks are a second line of defence.
"""

import json
import os
import re
import shlex
import sys
from pathlib import Path

KID_MODE_FILE = ".kid-mode"
SESSION_FILE = "KID_SESSION.md"
REMINDERS = {
    "learn": "Kid mode is on (learn mode): the kid types, give one small step.",
    "build": "Kid mode is on (build mode): build one small playable change, explain it simply, let the kid decide.",
    None: "Kid mode is on: if the mode isn't chosen yet, ask build or learn. Small steps either way.",
}
MODE_RE = re.compile(r"^\s*(?:-\s*)?mode\s*:\s*(build|learn)\b", re.IGNORECASE | re.MULTILINE)

NULL_DEVICES = {"/dev/null", "nul", "$null", "/dev/stdout", "/dev/stderr"}
CD_COMMANDS = {"cd", "chdir", "pushd", "set-location", "sl"}
WRAPPERS = {"sudo", "doas", "env", "command", "builtin", "exec", "nohup", "time",
            "nice", "ionice", "timeout", "call"}
POSIX_SHELLS = {"bash", "sh", "zsh", "dash", "ksh", "fish"}
POWERSHELLS = {"powershell", "pwsh"}


# ---------------------------------------------------------------- I/O

def read_input():
    raw = sys.stdin.read()
    return json.loads(raw) if raw.strip() else {}


def project_dir(data):
    folder = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
    return Path(folder).resolve()


def kid_mode_on(project):
    return (project / KID_MODE_FILE).is_file()


def coaching_mode(project):
    """Return (mode, locked). mode is "build", "learn" or None.

    A `mode:` line in .kid-mode means the parent chose it (locked); otherwise
    the "Mode:" line in KID_SESSION.md is the kid's current choice.
    """
    for name, locked in ((KID_MODE_FILE, True), (SESSION_FILE, False)):
        try:
            text = (project / name).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        match = MODE_RE.search(text)
        if match:
            return match.group(1).lower(), locked
    return None, False


def pre_tool_decision(decision, reason):
    print(json.dumps({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": reason,
        }
    }))


def deny(reason):
    pre_tool_decision("deny", reason)


def ask(reason):
    pre_tool_decision("ask", reason)


def add_context(event, text):
    print(json.dumps({
        "hookSpecificOutput": {"hookEventName": event, "additionalContext": text}
    }))


def run_guard(check):
    """Run a PreToolUse guard. `check(data, project)` returns None or (decision, reason).

    In kid mode a crash blocks the tool call (fail closed), so a bug can't
    silently switch a guard off. Outside kid mode the hooks never interfere.
    """
    try:
        data = read_input()
    except ValueError:
        return 0
    project = project_dir(data)
    if not kid_mode_on(project):
        return 0
    try:
        result = check(data, project)
    except Exception as exc:  # noqa: BLE001 - fail closed in kid mode
        deny(f"kid-coder safety check couldn't read this action ({type(exc).__name__}), "
             "so it was blocked. Try a simpler command.")
        return 0
    if result:
        pre_tool_decision(*result)
    return 0


# ---------------------------------------------------------------- shell parsing

class Uninspectable(Exception):
    """A command we can't safely read (encoded PowerShell, unbalanced quotes...)."""


def _tokenize(command):
    # Backslashes -> slashes keeps Windows paths intact through POSIX shlex.
    text = command.replace("\\", "/").replace("\r", "").replace("\n", " ; ")
    lexer = shlex.shlex(text, posix=True, punctuation_chars=";&|<>()")
    lexer.whitespace_split = True
    lexer.commenters = ""
    try:
        return list(lexer)
    except ValueError as exc:
        raise Uninspectable(str(exc)) from exc


def _is_separator(token):
    return bool(token) and set(token) <= set(";&|")


def _is_redirect(token):
    return bool(token) and set(token) <= set("<>&") and (">" in token or "<" in token)


def normalize_command(word):
    name = word.replace("\\", "/").rsplit("/", 1)[-1].lower()
    for ext in (".exe", ".cmd", ".bat", ".ps1"):
        if name.endswith(ext):
            name = name[: -len(ext)]
    return name


class Segment:
    """One simple command: name, arguments and redirect targets."""

    def __init__(self, name, args, redirects, via_xargs=False):
        self.name = name
        self.args = args
        self.redirects = redirects
        self.via_xargs = via_xargs

    def __repr__(self):
        return f"Segment({self.name!r}, {self.args!r}, {self.redirects!r})"


def _build_segment(tokens):
    words, redirects = [], []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok in ("(", ")"):
            i += 1
            continue
        if _is_redirect(tok):
            if not tok.endswith("&") and i + 1 < len(tokens) and tokens[i + 1] != "&":
                if ">" in tok:
                    redirects.append(tokens[i + 1])
                i += 2
            else:
                i += 2 if tok.endswith("&") else 1
            continue
        words.append(tok)
        i += 1

    via_xargs = False
    while words:
        head = normalize_command(words[0])
        if re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", words[0]):
            words = words[1:]
        elif head in WRAPPERS:
            words = words[1:]
            while words and words[0].startswith("-"):
                words = words[1:]
        elif head == "xargs":
            via_xargs = True
            words = words[1:]
            while words and words[0].startswith("-"):
                words = words[1:]
        else:
            break
    if not words:
        return None
    return Segment(normalize_command(words[0]), words[1:], redirects, via_xargs)


def _nested_command(seg):
    """If seg runs another shell's code (bash -c, powershell -Command...), return that code."""
    lowered = [a.lower() for a in seg.args]
    if seg.name in POSIX_SHELLS and "-c" in lowered:
        i = lowered.index("-c")
        return seg.args[i + 1] if i + 1 < len(seg.args) else ""
    if seg.name in POWERSHELLS:
        for flag in ("-encodedcommand", "-enc", "-e", "-ec"):
            if flag in lowered:
                raise Uninspectable("encoded PowerShell command")
        for flag in ("-command", "-c"):
            if flag in lowered:
                i = lowered.index(flag)
                return " ".join(seg.args[i + 1:])
    if seg.name == "cmd":
        for flag in ("/c", "/k"):
            if flag in lowered:
                i = lowered.index(flag)
                return " ".join(seg.args[i + 1:])
    if seg.name in ("eval", "invoke-expression", "iex"):
        return " ".join(seg.args)
    return None


def segments(command, depth=0):
    """Yield each simple command in a shell command line, unwrapping nested shells."""
    if depth > 3:
        raise Uninspectable("too deeply nested")
    current = []
    for tok in _tokenize(command) + [";"]:
        if _is_separator(tok):
            seg = _build_segment(current) if current else None
            current = []
            if seg is None:
                continue
            nested = _nested_command(seg)
            if nested is not None:
                yield from segments(nested, depth + 1)
            else:
                yield seg
        else:
            current.append(tok)


# ---------------------------------------------------------------- paths

_HOME_VARS = ("$HOME", "${HOME}", "$env:USERPROFILE", "$env:HOME", "%USERPROFILE%", "%HOMEPATH%")
_PROJECT_VARS = ("${CLAUDE_PROJECT_DIR}", "$CLAUDE_PROJECT_DIR", "$env:CLAUDE_PROJECT_DIR")


def _replace_ci(text, old, new):
    return re.sub(re.escape(old), lambda _m: new, text, flags=re.IGNORECASE)


def expand_path(word, cwd, project):
    """Turn a shell word into an absolute Path, or None if it can't be known."""
    w = word.strip()
    home = str(Path.home()).replace("\\", "/")
    for var in _PROJECT_VARS:
        w = _replace_ci(w, var, str(project).replace("\\", "/"))
    for var in _HOME_VARS:
        w = _replace_ci(w, var, home)
    w = _replace_ci(w, "${PWD}", str(cwd).replace("\\", "/"))
    w = _replace_ci(w, "$PWD", str(cwd).replace("\\", "/"))
    if w == "~" or w.startswith("~/"):
        w = home + w[1:]
    elif w.startswith("~"):
        return None  # ~otheruser
    if "$" in w or re.search(r"%[A-Za-z_]+%", w) or "`" in w:
        return None
    if os.name == "nt":
        m = re.match(r"^/([a-zA-Z])(/.*)?$", w)  # Git Bash style /c/Users/...
        if m:
            w = f"{m.group(1)}:/{(m.group(2) or '/').lstrip('/')}"
    path = Path(w)
    if not path.is_absolute():
        path = Path(cwd) / path
    return Path(os.path.normpath(str(path)))


def _norm(path):
    return os.path.normcase(os.path.normpath(str(path)))


def is_inside(path, folder):
    try:
        real = Path(path).resolve()
    except (OSError, RuntimeError):
        real = Path(path)
    p, f = _norm(real), _norm(Path(folder).resolve())
    return p == f or p.startswith(f.rstrip(os.sep) + os.sep)


def is_null_device(word):
    return word.replace("\\", "/").lower() in NULL_DEVICES
