#!/usr/bin/env python3
"""Validate every skills/<name>/SKILL.md against the Agent Skills spec.

Checks (standard library only):
- frontmatter exists and has ONLY `name` and `description`
- name: 1-64 chars, a-z 0-9 and single hyphens, matches the folder name
- description: 1-200 chars (Claude.ai's upload limit; the spec allows 1024), plain YAML scalar (no ': ' or ' #' that would break parsers)
- kid-coder SKILL.md stays under 200 lines; all SKILL.md under 500 lines
- every relative markdown link in the skill resolves and stays inside the skill folder
- skill text does not name agent-specific tools

Usage: python tests/validate_skills.py [repo_root]
Exit code 0 = all good, 1 = problems found.
"""

import re
import sys
from pathlib import Path

ALLOWED_KEYS = {"name", "description"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
LINE_LIMITS = {"kid-coder": 200}
DEFAULT_LINE_LIMIT = 500

# Tool names that only exist in specific agents. Skill text must stay neutral.
AGENT_TOOL_PATTERNS = [
    r"\bBash tool\b", r"\bWrite tool\b", r"\bEdit tool\b", r"\bRead tool\b",
    r"\bWebFetch\b", r"\bWebSearch\b", r"\bNotebookEdit\b", r"\bMultiEdit\b",
    r"\bTodoWrite\b", r"\bAskUserQuestion\b", r"\bshell_command\b",
    r"\brun_shell_command\b", r"\bapply_patch\b", r"\bwrite_file\b",
    r"\bCLAUDE_PLUGIN_ROOT\b", r"/kid-coder:",
]


def parse_frontmatter(text):
    """Return (dict, body_start_line) or raise ValueError."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md must start with '---' frontmatter")
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        raise ValueError("frontmatter is not closed with '---'")
    data = {}
    for raw in lines[1:end]:
        if not raw.strip():
            continue
        if raw.startswith((" ", "\t")):
            raise ValueError(f"nested or multi-line values are not allowed: {raw!r}")
        key, sep, value = raw.partition(":")
        if not sep:
            raise ValueError(f"not a 'key: value' line: {raw!r}")
        key, value = key.strip(), value.strip()
        if key in data:
            raise ValueError(f"duplicate key: {key}")
        data[key] = value
    return data, end + 1


def check_scalar(value):
    """Plain YAML scalars break on ': ' and ' #'; quoted strings are fine."""
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1], None
    if ": " in value or " #" in value or value[:1] in "[{&*!|>%@`\"'":
        return value, "description must be quoted (contains YAML special characters)"
    return value, None


def validate_skill(skill_dir):
    errors = []
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return [f"{skill_dir}: missing SKILL.md"]
    text = skill_md.read_text(encoding="utf-8")
    try:
        meta, _ = parse_frontmatter(text)
    except ValueError as exc:
        return [f"{skill_md}: {exc}"]

    extra = set(meta) - ALLOWED_KEYS
    missing = ALLOWED_KEYS - set(meta)
    if extra:
        errors.append(f"{skill_md}: only name and description allowed, found {sorted(extra)}")
    if missing:
        errors.append(f"{skill_md}: missing {sorted(missing)}")

    name = meta.get("name", "")
    if not (1 <= len(name) <= 64):
        errors.append(f"{skill_md}: name must be 1-64 characters")
    if not NAME_RE.match(name):
        errors.append(f"{skill_md}: name {name!r} must be lowercase letters, digits and single hyphens")
    if name != skill_dir.name:
        errors.append(f"{skill_md}: name {name!r} must match folder {skill_dir.name!r}")

    desc, problem = check_scalar(meta.get("description", ""))
    if problem:
        errors.append(f"{skill_md}: {problem}")
    if not (1 <= len(desc) <= 200):
        errors.append(f"{skill_md}: description must be 1-200 characters (has {len(desc)})")

    limit = LINE_LIMITS.get(skill_dir.name, DEFAULT_LINE_LIMIT)
    n_lines = len(text.splitlines())
    if n_lines > limit:
        errors.append(f"{skill_md}: {n_lines} lines, limit is {limit}")

    root = skill_dir.resolve()
    for md in sorted(skill_dir.rglob("*.md")):
        content = md.read_text(encoding="utf-8")
        for target in LINK_RE.findall(content):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = (md.parent / target.split("#", 1)[0]).resolve()
            rel = md.relative_to(skill_dir)
            if root not in path.parents and path != root:
                errors.append(f"{skill_dir.name}/{rel}: link {target} leaves the skill folder")
            elif not path.exists():
                errors.append(f"{skill_dir.name}/{rel}: broken link {target}")
        for pattern in AGENT_TOOL_PATTERNS:
            if re.search(pattern, content):
                errors.append(f"{skill_dir.name}/{md.relative_to(skill_dir)}: names an agent-specific tool ({pattern})")
    return errors


def main(argv):
    repo = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    skills_root = repo / "skills"
    # Folders with no files at all are ignored (git can't track them anyway).
    skill_dirs = sorted(p for p in skills_root.iterdir()
                        if p.is_dir() and any(f.is_file() for f in p.rglob("*"))) if skills_root.is_dir() else []
    if not skill_dirs:
        print(f"No skills found under {skills_root}")
        return 1
    errors = []
    for skill_dir in skill_dirs:
        errors.extend(validate_skill(skill_dir))
    if errors:
        print("Skill validation FAILED:")
        for e in errors:
            print("  - " + e)
        return 1
    print(f"OK: {len(skill_dirs)} skills valid ({', '.join(d.name for d in skill_dirs)})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
