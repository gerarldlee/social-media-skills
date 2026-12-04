#!/usr/bin/env python3
"""Install the bundled skills for Codex and Claude Code without overwriting."""

import argparse
import os
from pathlib import Path
import shutil
import sys

SKILLS = (
    "instagram-ads-manager", "instagram-organic-posting",
    "reddit-ads-manager", "reddit-organic-posting",
    "tiktok-ads-manager", "tiktok-organic-posting", "x-ads-manager", "x-organic-posting",
    "youtube-audit", "youtube-chapters", "youtube-comment", "youtube-edit", "youtube-package", "youtube-plan",
    "youtube-retention", "youtube-script", "youtube-seo", "youtube-shorts", "youtube-viral",
    "instagram-audit",
    "instagram-caption",
    "instagram-carousel",
    "instagram-comment",
    "instagram-dm",
    "instagram-human",
    "instagram-plan",
    "instagram-profile",
    "instagram-reel",
    "instagram-reply",
    "instagram-repurpose",
    "instagram-story",
    "instagram-viral",
)


def files(directory):
    return {
        str(path.relative_to(directory)): path.read_bytes()
        for path in directory.rglob("*")
        if path.is_file() and path.name != ".DS_Store"
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", choices=("both", "codex", "claude"), default="both")
    parser.add_argument("--check", action="store_true", help="Check sources and destinations without installing")
    args = parser.parse_args()
    bundle = Path(__file__).resolve().parent
    codex_home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    destinations = []
    if args.target in ("both", "codex"):
        destinations.append(codex_home / "skills")
    if args.target in ("both", "claude"):
        destinations.append(Path.home() / ".claude" / "skills")

    sources = {}
    for name in SKILLS:
        source = bundle / name
        if not (source / "SKILL.md").is_file():
            raise RuntimeError(f"Missing skill entrypoint: {source / 'SKILL.md'}")
        sources[name] = files(source)

    # Check all destinations before creating or copying anything.
    for destination in destinations:
        for name in SKILLS:
            target = destination / name
            if target.is_symlink() or (target.exists() and (not target.is_dir() or files(target) != sources[name])):
                raise RuntimeError(f"A different skill already exists at {target}; nothing overwritten.")

    if args.check:
        print(f"Checked {len(SKILLS)} skills and {len(destinations)} destination(s); nothing installed.")
        return

    for destination in destinations:
        destination.mkdir(parents=True, exist_ok=True)
        for name in SKILLS:
            target = destination / name
            if target.exists():
                print(f"Already installed: {target}")
                continue
            shutil.copytree(bundle / name, target, ignore=shutil.ignore_patterns(".DS_Store"))
            if files(target) != sources[name]:
                raise RuntimeError(f"Installation verification failed; inspect {target}.")
            print(f"Installed and verified: {target}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError) as exc:
        print(f"Installation stopped: {exc}", file=sys.stderr)
        sys.exit(1)
