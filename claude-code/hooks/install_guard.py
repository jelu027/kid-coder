#!/usr/bin/env python3
"""install-guard: in kid mode, installs need the parent's OK.

Package managers and installers (pip, npm, npx, brew, apt, winget, ...) are not
run silently. The hook answers "ask", so Claude Code shows its permission
prompt and the parent decides.
"""

import sys

import _common as c

SHELL_TOOLS = {"Bash", "PowerShell"}

ALWAYS = {"pipx", "npx", "pnpx", "bunx", "uvx", "conda", "mamba", "micromamba",
          "easy_install", "pipenv", "install-module", "install-package",
          "install-script", "install-psresource", "add-appxpackage", "rustup",
          "sdkmanager", "nvm", "pyenv", "asdf"}

SUBCOMMANDS = {
    "pip": {"install", "download", "wheel", "uninstall"},
    "pip3": {"install", "download", "wheel", "uninstall"},
    "npm": {"install", "i", "isntall", "add", "ci", "update", "up", "upgrade",
            "exec", "x", "link", "uninstall", "remove", "rm"},
    "yarn": {"add", "install", "global", "up", "upgrade", "dlx", "remove"},
    "pnpm": {"add", "install", "i", "update", "up", "dlx", "remove"},
    "bun": {"add", "install", "i", "x", "remove"},
    "brew": {"install", "reinstall", "upgrade", "tap", "uninstall"},
    "port": {"install", "upgrade"},
    "apt": {"install", "upgrade", "full-upgrade", "dist-upgrade", "remove", "purge"},
    "apt-get": {"install", "upgrade", "dist-upgrade", "remove", "purge"},
    "aptitude": {"install", "upgrade"},
    "dnf": {"install", "upgrade", "update", "remove"},
    "yum": {"install", "upgrade", "update", "remove"},
    "zypper": {"install", "in", "update", "up", "remove"},
    "apk": {"add", "upgrade", "del"},
    "snap": {"install", "refresh", "remove"},
    "flatpak": {"install", "update", "uninstall"},
    "winget": {"install", "upgrade", "add", "uninstall", "remove"},
    "choco": {"install", "upgrade", "uninstall"},
    "scoop": {"install", "update", "uninstall"},
    "gem": {"install", "update", "uninstall"},
    "cargo": {"install", "add", "binstall"},
    "go": {"install", "get"},
    "uv": {"pip", "add", "tool", "sync", "install", "remove"},
    "poetry": {"add", "install", "remove"},
    "deno": {"install", "add"},
    "composer": {"require", "install", "global"},
    "dotnet": {"tool", "add"},
    "nix-env": {"-i", "--install", "-u", "--upgrade"},
    "pacman": set(),  # handled below (-S, -U)
}

PYTHONS = {"python", "python3", "py"}


def first_word(args):
    return next((a.lower() for a in args if not a.startswith("-")), "")


def is_install(seg):
    name, args = seg.name, seg.args
    lowered = [a.lower() for a in args]
    if name in ALWAYS:
        return True
    if (name in PYTHONS or name.startswith("python3.")) and "-m" in lowered:
        i = lowered.index("-m")
        module = lowered[i + 1] if i + 1 < len(lowered) else ""
        if module in ("pip", "ensurepip", "pipx", "uv"):
            return True
    if name == "pacman":
        return any(a.startswith(("-s", "-u")) for a in lowered)
    if name == "nix-env":
        return any(a in SUBCOMMANDS["nix-env"] for a in lowered)
    if name in ("npm", "pnpm", "yarn", "bun") and ("-g" in lowered or "--global" in lowered):
        return True
    if name == "yarn" and not args:
        return True  # bare `yarn` installs dependencies
    if name in ("code", "cursor", "codium", "code-insiders") and "--install-extension" in lowered:
        return True
    if name in SUBCOMMANDS:
        return first_word(args) in SUBCOMMANDS[name]
    return False


def check(data, project):
    if data.get("tool_name") not in SHELL_TOOLS:
        return None
    command = (data.get("tool_input") or {}).get("command") or ""
    try:
        segs = list(c.segments(command))
    except c.Uninspectable:
        return None  # folder-guard blocks unreadable commands
    for seg in segs:
        if is_install(seg):
            shown = " ".join([seg.name] + seg.args)[:120]
            return "ask", (
                f"kid-coder install-guard: '{shown}' would install software. Kid mode is on, "
                "so only the parent can approve installs. Parent: allow it only if you "
                "want this installed on your computer. Otherwise choose no, and the coach "
                "will find a no-install way.")
    return None


if __name__ == "__main__":
    sys.exit(c.run_guard(check))
