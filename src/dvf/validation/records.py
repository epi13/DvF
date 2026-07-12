"""Parsing helpers for Markdown research records."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def read_front_matter(path: Path) -> dict[str, Any]:
    """Read YAML front matter from a Markdown file.

    Raises ValueError when delimiters, YAML, or the mapping shape are invalid.
    """
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening YAML front-matter delimiter")
    try:
        end = lines.index("---", 1)
    except ValueError as error:
        raise ValueError("missing closing YAML front-matter delimiter") from error
    try:
        value = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as error:
        raise ValueError(f"malformed YAML front matter: {error}") from error
    if not isinstance(value, dict):
        raise ValueError("front matter must be a mapping")
    return value
