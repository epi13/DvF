from __future__ import annotations

import shutil
from collections.abc import Iterator
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).parents[1]


@pytest.fixture
def repository_copy(tmp_path: Path) -> Iterator[Path]:
    """Provide an isolated copy of the bootstrapped repository."""
    target = tmp_path / "repository"
    shutil.copytree(
        PROJECT_ROOT,
        target,
        ignore=shutil.ignore_patterns(".git", ".venv", "site", "__pycache__", "*.egg-info"),
    )
    yield target
