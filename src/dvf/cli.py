"""Command-line interface for DvF repository tools."""

from __future__ import annotations

import argparse
from pathlib import Path

from dvf.validation.repository import validate_repository


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(prog="dvf")
    subparsers = parser.add_subparsers(dest="command", required=True)
    validate = subparsers.add_parser("validate", help="validate repository records")
    validate.add_argument("--strict", action="store_true", help="promote warnings to errors")
    validate.add_argument("--root", type=Path, default=Path.cwd(), help=argparse.SUPPRESS)
    return parser


def main(argv: list[str] | None = None) -> int:
    """Run the DvF command-line interface."""
    args = build_parser().parse_args(argv)
    if args.command == "validate":
        report = validate_repository(args.root, strict=args.strict)
        for message in report.messages:
            print(f"{message.level.upper()}: {message.path}: {message.text}")
        print(f"Validation completed with {len(report.errors)} error(s).")
        return 1 if report.errors else 0
    return 2
