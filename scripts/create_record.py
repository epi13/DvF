#!/usr/bin/env python3
"""Create a research record from a repository template."""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    """Copy a selected template to a new, non-existing record path."""
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "kind", choices=["questions", "claims", "hypotheses", "assumptions", "evidence"]
    )
    parser.add_argument("filename", help="new Markdown filename, for example C-2026-001.md")
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if Path(args.filename).name != args.filename or not args.filename.endswith(".md"):
        parser.error("filename must be a plain .md filename")
    directory = args.root / "research" / args.kind
    destination = directory / args.filename
    if destination.exists():
        parser.error(f"record already exists: {destination}")
    destination.write_text(
        (directory / "TEMPLATE.md").read_text(encoding="utf-8"), encoding="utf-8"
    )
    print(destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
