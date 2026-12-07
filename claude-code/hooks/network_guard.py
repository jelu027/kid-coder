#!/usr/bin/env python3
"""network-guard: in kid mode, block network access.

Blocks web tools (WebFetch, WebSearch), download and remote-access commands
(curl, wget, Invoke-WebRequest, ssh, git clone/pull/push, ...), opening
websites, and commands that contain web addresses.
"""

import re
import sys

import _common as c

SHELL_TOOLS = {"Bash", "PowerShell"}
WEB_TOOLS = {"WebFetch", "WebSearch"}

NETWORK_COMMANDS = {
    "curl", "wget", "invoke-webrequest", "iwr", "invoke-restmethod", "irm",
    "start-bitstransfer", "bitsadmin", "ssh", "scp", "sftp", "ftp", "tftp",
    "telnet", "nc", "ncat", "netcat", "socat", "aria2c", "http", "https",
    "lynx", "w3m", "links", "ping", "nslookup", "dig", "test-netconnection",
    "test-connection", "gh", "hub", "rclone", "certutil",
}
GIT_NETWORK = {"clone", "fetch", "pull", "push", "ls-remote", "submodule", "remote"}
OPENERS = {"open", "xdg-open", "start", "start-process", "saps", "explorer",
           "sensible-browser", "firefox", "chrome", "msedge", "safari"}
URL_RE = re.compile(r"\b(?:https?|ftp|wss?)://|\bwww\.[a-z0-9-]+\.[a-z]", re.IGNORECASE)
NET_CODE_RE = re.compile(
    r"urllib|requests\.|http\.client|http\.server|socket\.|urlopen|fetch\(|XMLHttpRequest|"
    r"WebClient|Net\.Http|socketserver|smtplib|ftplib",
    re.IGNORECASE)
CODE_RUNNERS = {"python", "python3", "py", "node", "deno", "bun", "ruby", "perl", "php"}


def blocked(seg):
    name, args = seg.name, seg.args
    lowered = [a.lower() for a in args]
    if name in NETWORK_COMMANDS:
        return True
    if name == "git":
        sub = next((a for a in lowered if not a.startswith("-")), "")
        return sub in GIT_NETWORK
    if any(URL_RE.search(a) for a in args):
        return True
    if name in OPENERS and any(URL_RE.search(a) or a.startswith("www.") for a in args):
        return True
    if name in CODE_RUNNERS or name.startswith("python3."):
        if "-m" in lowered:
            i = lowered.index("-m")
            if i + 1 < len(lowered) and lowered[i + 1] in ("http.server", "webbrowser"):
                return True
        return any(NET_CODE_RE.search(a) for a in args)
    return False


def check(data, project):
    tool = data.get("tool_name")
    if tool in WEB_TOOLS:
        return "deny", (
            f"kid-coder network-guard blocked {tool}. Kid mode is on, so there is no web "
            "access. Explain things from what you already know, and if a website would "
            "help, note it for the parent in PROGRESS.md instead.")
    if tool not in SHELL_TOOLS:
        return None
    command = (data.get("tool_input") or {}).get("command") or ""
    try:
        segs = list(c.segments(command))
    except c.Uninspectable:
        return None  # folder-guard blocks unreadable commands
    for seg in segs:
        if blocked(seg):
            shown = " ".join([seg.name] + seg.args)[:120]
            return "deny", (
                f"kid-coder network-guard blocked '{shown}'. Kid mode is on, so nothing is "
                "downloaded, uploaded or opened online, and kid programs run offline. "
                "Find an offline way, and note it for the parent in PROGRESS.md.")
    return None


if __name__ == "__main__":
    sys.exit(c.run_guard(check))
