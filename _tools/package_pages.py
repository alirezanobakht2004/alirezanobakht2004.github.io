"""Stage only the public static site for GitHub Pages."""
from argparse import ArgumentParser
from pathlib import Path
from shutil import copy2, copytree

from build_site import ROOT, outputs


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="New staging directory outside the source checkout.")
    target = parser.parse_args().directory.resolve()
    if target == ROOT or ROOT in target.parents or target.exists():
        parser.error("Use a new directory outside the source checkout.")
    target.mkdir(parents=True)
    for folder in ("assets", "css", "js"):
        copytree(ROOT / folder, target / folder)
    for route, _ in outputs():
        if route.startswith(("_", "assets/")):
            continue
        destination = target / route
        destination.parent.mkdir(parents=True, exist_ok=True)
        copy2(ROOT / route, destination)
    print(f"Staged public portfolio assets at {target}.")


if __name__ == "__main__":
    main()
