#!/usr/bin/env python3
"""install-guard: in kid mode, safe installs go ahead and unsafe ones are blocked.

Works for every language the kid might learn. Assumes no grown-up is
watching, so nothing depends on someone answering a prompt:
- Libraries on kid-coder's safe list (see skills/kid-coder/references/
  safe-libraries.md), installed the safe way, are allowed without a prompt.
- Everything else is denied: unknown packages, installs from links, git or
  files, custom package sources, global or system installs, sudo, npx, and
  other languages' package managers (cargo add, go get, gem, NuGet, luarocks...).
- Normal run and build commands (dotnet run, go run, cargo run, javac, g++...)
  pass through untouched.
Parents can allow more packages with `allow: <name>` lines in `.kid-mode`.
"""

import json
import re
import sys

import _common as c

SHELL_TOOLS = {"Bash", "PowerShell"}

SAFE_PYTHON = {"pygame", "pygame-ce", "pgzero", "arcade", "pyglet", "pillow",
               "matplotlib", "numpy", "rich", "colorama"}
SAFE_NPM = {"phaser", "p5", "three", "kaplay", "kaboom", "matter-js", "howler",
            "canvas-confetti"}

PIP_OK_FLAGS = {"--user", "-u", "--upgrade", "-q", "--quiet", "--no-cache-dir",
                "--disable-pip-version-check", "--no-warn-script-location", "--pre"}
NPM_OK_FLAGS = {"--save", "-s", "--save-dev", "-d", "--save-exact", "-e", "--no-audit",
                "--no-fund", "--silent", "--quiet"}
PIP_READ_ONLY = {"list", "show", "freeze", "check", "--version", "-v", "help", "--help"}

SYSTEM_INSTALLERS = {"brew", "port", "apt", "apt-get", "aptitude", "dnf", "yum", "zypper",
                     "apk", "snap", "flatpak", "winget", "choco", "scoop", "pacman",
                     "nix-env", "add-appxpackage", "install-module", "install-package",
                     "install-script", "install-psresource", "msiexec"}
CODE_RUNNERS = {"npx", "pnpx", "bunx", "uvx", "pipx"}
OTHER_INSTALLERS = {"conda", "mamba", "micromamba", "easy_install", "pipenv", "poetry", "gem",
                    "cargo", "go", "rustup", "sdkmanager", "nvm", "pyenv", "asdf", "deno",
                    "composer", "dotnet", "uv", "luarocks", "nuget", "bundle", "bundler",
                    "vcpkg", "conan", "swift"}
OTHER_INSTALL_WORDS = {"install", "i", "add", "get", "binstall", "require", "sync", "tool",
                       "pip", "global", "create", "update", "upgrade", "restore", "package"}
PYTHONS = {"python", "python3", "py"}


def parent_allowed(project):
    """Extra packages from `allow: a, b` lines in .kid-mode."""
    try:
        text = (project / c.KID_MODE_FILE).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return set()
    names = set()
    for line in text.splitlines():
        m = re.match(r"\s*allow\s*:\s*(.+)", line, re.IGNORECASE)
        if m:
            names.update(norm(n) for n in re.split(r"[,\s]+", m.group(1)) if n.strip())
    return names


def norm(name):
    return re.sub(r"[-_.]+", "-", name.strip().lower())


def pip_name(spec):
    """'Pygame[extra]==2.6' -> 'pygame'; None if it's a link, file or path."""
    if re.search(r"[/\\:@]|^\.|\.whl$|\.tar\.gz$|\.zip$", spec):
        return None
    name = re.split(r"[\[=<>!~;\s]", spec, maxsplit=1)[0]
    return norm(name) if re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", name) else None


def npm_name(spec):
    """'phaser@3.80' -> 'phaser'; None for scoped, git, url or file specs."""
    if spec.startswith("@") or re.search(r"[/\\:]", spec):
        return None
    name = spec.split("@", 1)[0]
    return name.lower() if re.fullmatch(r"[a-z0-9][a-z0-9._-]*", name.lower()) else None


def check_pip(args, safe, label):
    """args start after 'pip'. Returns (verdict, message): verdict in safe/deny/other."""
    words = [a for a in args if not a.startswith("-")]
    sub = words[0].lower() if words else ""
    if not sub or sub in PIP_READ_ONLY:
        return "other", None
    if sub != "install":
        return "deny", f"'{label}' changes installed software"
    rest = args[args.index(words[0]) + 1:]
    names = []
    for a in rest:
        low = a.lower()
        if a.startswith("-"):
            if low not in PIP_OK_FLAGS:
                return "deny", f"the option {a} can install from places kid-coder can't check"
            continue
        name = pip_name(a)
        if name is None:
            return "deny", f"'{a}' is a link, file or path, not a package name"
        if name not in safe:
            return "deny", f"'{name}' isn't on kid-coder's safe list"
        names.append(name)
    if not names:
        return "deny", "no package name was given"
    return "safe", None


def package_json_safe(cwd, safe):
    try:
        data = json.loads((cwd / "package.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False, "there is no package.json to check"
    deps = {**data.get("dependencies", {}), **data.get("devDependencies", {})}
    bad = [d for d in deps if d.lower() not in safe]
    if bad:
        return False, f"package.json includes '{bad[0]}', which isn't on kid-coder's safe list"
    if data.get("scripts", {}).keys() & {"preinstall", "install", "postinstall", "prepare"}:
        return False, "package.json has install scripts"
    return True, None


def check_npm(name, args, safe, cwd):
    words = [a for a in args if not a.startswith("-")]
    sub = words[0].lower() if words else ""
    lowered = [a.lower() for a in args]
    if "-g" in lowered or "--global" in lowered or any(a.startswith("--prefix") for a in lowered):
        return "deny", "global installs change the whole computer"
    adds = {"npm": {"install", "i", "add", "isntall"}, "yarn": {"add"}, "pnpm": {"add", "install", "i"},
            "bun": {"add", "install", "i"}}[name]
    bare = {"npm": {"install", "i", "ci", "update", "up"}, "yarn": {"install", "upgrade", ""},
            "pnpm": {"install", "i", "update", "up"}, "bun": {"install", "i", "update"}}[name]
    if sub in ("exec", "x", "dlx", "create") or (sub == "init" and len(words) > 1):
        return "deny", f"'{name} {sub}' downloads and runs code"
    if not sub and args:
        return "other", None  # flags only, e.g. --version
    if sub in adds or sub in bare:
        pkgs = words[1:]
        if not pkgs:
            ok, why = package_json_safe(cwd, safe)
            return ("safe", None) if ok else ("deny", why)
        for a in args[args.index(words[0]) + 1:]:
            if a.startswith("-"):
                if a.lower() not in NPM_OK_FLAGS:
                    return "deny", f"the option {a} isn't allowed in kid mode"
                continue
            n = npm_name(a)
            if n is None:
                return "deny", f"'{a}' is a link, file or scoped package kid-coder can't check"
            if n not in safe:
                return "deny", f"'{n}' isn't on kid-coder's safe list"
        return "safe", None
    return "other", None


def classify(seg, project, cwd, extra):
    name, args = seg.name, seg.args
    lowered = [a.lower() for a in args]
    if name in SYSTEM_INSTALLERS:
        if name in ("brew", "winget", "choco", "scoop", "apt", "apt-get", "dnf", "yum", "snap",
                    "flatpak", "zypper", "apk", "port", "aptitude") and \
           not any(w in lowered for w in ("install", "upgrade", "reinstall", "add", "update", "tap", "remove", "uninstall")):
            return "other", None
        return "deny", f"'{name}' installs software for the whole computer"
    if name in CODE_RUNNERS:
        return "deny", f"'{name}' downloads and runs code"
    if name in OTHER_INSTALLERS:
        sub = next((a for a in lowered if not a.startswith("-")), "")
        if sub in OTHER_INSTALL_WORDS:
            return "deny", f"'{name} {sub}' isn't one of kid-coder's safe ways to install"
        return "other", None
    if name in ("code", "cursor", "codium", "code-insiders") and "--install-extension" in lowered:
        return "deny", "editor extensions aren't installed in kid mode"
    if name in ("pip", "pip3"):
        return check_pip(args, SAFE_PYTHON | extra, f"{name} {' '.join(args)}")
    if name in PYTHONS or name.startswith("python3."):
        if "-m" in lowered:
            i = lowered.index("-m")
            module = lowered[i + 1] if i + 1 < len(lowered) else ""
            if module in ("pip", "pip3"):
                return check_pip(args[i + 2:], SAFE_PYTHON | extra, "pip " + " ".join(args[i + 2:]))
            if module in ("ensurepip", "pipx", "uv"):
                return "deny", f"'python -m {module}' isn't one of kid-coder's safe ways to install"
        return "other", None
    if name in ("npm", "yarn", "pnpm", "bun"):
        return check_npm(name, args, SAFE_NPM | extra, cwd)
    return "other", None


def check(data, project):
    if data.get("tool_name") not in SHELL_TOOLS:
        return None
    command = (data.get("tool_input") or {}).get("command") or ""
    try:
        segs = list(c.segments(command))
    except c.Uninspectable:
        return None  # folder-guard blocks unreadable commands
    cwd = c.Path(data.get("cwd") or project)
    extra = parent_allowed(project)
    has_sudo = re.search(r"(^|[\s;&|(])(sudo|doas)\s", command) is not None
    verdicts = []
    for seg in segs:
        if seg.name in c.CD_COMMANDS:
            target = next((a for a in seg.args if not a.startswith("-")), "~")
            cwd = c.expand_path(target, cwd, project) or cwd
            verdicts.append("cd")
            continue
        verdict, why = classify(seg, project, cwd, extra)
        if verdict == "safe" and has_sudo:
            verdict, why = "deny", "installs never use sudo"
        if verdict == "deny":
            shown = " ".join([seg.name] + seg.args)[:120]
            return "deny", (
                f"kid-coder install-guard blocked '{shown}': {why}. Nothing was installed. "
                "Tell the kid in one friendly sentence that it isn't on your safe list, offer a "
                "safe alternative, and note it under 'Blocked or skipped' for the parent. "
                "(Parents can allow more packages with 'allow: <name>' lines in .kid-mode.)")
        verdicts.append(verdict)
    if verdicts and all(v in ("safe", "cd") for v in verdicts) and "safe" in verdicts:
        return "allow", "kid-coder install-guard: every package is on kid-coder's safe list."
    return None


if __name__ == "__main__":
    sys.exit(c.run_guard(check))
