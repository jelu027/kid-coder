#!/usr/bin/env python3
"""Create a new kid-coder project folder with a starter file.

Examples:
  python3 scripts/new_project.py space-zapper --world games
  python3 scripts/new_project.py rainbow --world art --tool html
  python3 scripts/new_project.py castle --world stories --where ~/kid-projects

The folder is created inside --where (default: a 'kid-projects' folder in your
home folder). It never overwrites anything that already exists.
"""

import argparse
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
STARTERS = REPO_ROOT / "templates" / "starter-files"

WORLDS = {
    "games": "games",
    "art": "art-and-animation",
    "art-and-animation": "art-and-animation",
    "stories": "stories-and-adventures",
    "stories-and-adventures": "stories-and-adventures",
}

STARTER_FILES = {
    ("games", "python"): "guess_game.py",
    ("games", "html"): "game.html",
    ("art-and-animation", "python"): "turtle_art.py",
    ("art-and-animation", "html"): "canvas.html",
    ("stories-and-adventures", "python"): "adventure.py",
    ("stories-and-adventures", "html"): "story.html",
}


def safe_folder_name(name):
    """Lowercase letters, digits and hyphens only, e.g. 'Space Zapper!' -> 'space-zapper'."""
    cleaned = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return cleaned[:40].strip("-")


def create_project(name, world, tool, where):
    """Create the project and return (folder, starter_path). Raises ValueError on problems."""
    folder_name = safe_folder_name(name)
    if not folder_name:
        raise ValueError("Please use a project name with some letters or numbers in it.")
    world_dir = WORLDS.get(world)
    if world_dir is None:
        raise ValueError(f"Unknown world {world!r}. Choose: games, art, stories.")
    starter_name = STARTER_FILES[(world_dir, tool)]
    source = STARTERS / world_dir / starter_name
    if not source.is_file():
        raise ValueError(f"Starter file is missing: {source}")

    where = Path(where).expanduser().resolve()
    folder = where / folder_name
    if folder.exists() and any(folder.iterdir()):
        raise ValueError(f"{folder} already exists and isn't empty. Pick another name.")

    folder.mkdir(parents=True, exist_ok=True)
    target = folder / starter_name
    shutil.copyfile(source, target)
    return folder, target


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Create a kid-coder project folder with a starter file.")
    parser.add_argument("name", help="project name, e.g. space-zapper")
    parser.add_argument("--world", default="games",
                        help="games, art, or stories (default: games)")
    parser.add_argument("--tool", choices=["python", "html"], default="python",
                        help="python (default) or html (opens in a browser)")
    parser.add_argument("--where", default=str(Path.home() / "kid-projects"),
                        help="folder to create the project in (default: ~/kid-projects)")
    args = parser.parse_args(argv)

    try:
        folder, starter = create_project(args.name, args.world, args.tool, args.where)
    except ValueError as exc:
        print("Could not create the project: " + str(exc))
        return 1

    print(f"Created {folder}")
    print(f"Starter file: {starter.name}")
    print()
    print("Next steps:")
    print(f"  1. Open your AI coding tool in this folder: {folder}")
    print("  2. Say: \"Let's start a kid-coder session.\"")
    print("     (Claude Code with the plugin: type /kid-coder:kid-start)")
    if args.tool == "python":
        print(f"  3. Your kid runs the program with:  python3 {starter.name}")
        print(f"     (Windows: python {starter.name})")
    else:
        print(f"  3. Your kid opens {starter.name} by double-clicking it.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
