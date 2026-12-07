"""Build one upload-ready zip per chat skill, for Claude and ChatGPT.

  python scripts/build_zips.py            # writes dist/kid-coder.zip and dist/kid-project-planner.zip
  python scripts/build_zips.py --out DIR

Each zip holds the skill folder itself (kid-coder/SKILL.md, ...), the layout
Claude.ai expects. The release workflow runs this when a version tag is pushed.
"""

import argparse
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
# The skills that work in a chat app. The others manage folders, hooks and files.
CHAT_SKILLS = ["kid-coder", "kid-project-planner"]
SKIP = {"__pycache__", ".DS_Store", "Thumbs.db"}


def build(skill, out_dir):
    src = REPO / "skills" / skill
    target = out_dir / f"{skill}.zip"
    files = sorted(p for p in src.rglob("*") if p.is_file() and not SKIP & set(p.parts))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as zf:
        for path in files:
            # Fixed timestamps so the same files always give the same zip.
            info = zipfile.ZipInfo(f"{skill}/{path.relative_to(src).as_posix()}", (2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            zf.writestr(info, path.read_bytes())
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=str(REPO / "dist"), help="output folder (default: dist/)")
    args = parser.parse_args(argv)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    for skill in CHAT_SKILLS:
        print(build(skill, out_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main())
