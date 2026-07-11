from __future__ import annotations

from pathlib import Path

from dvf.cli import main
from dvf.validation.repository import REQUIRED_ROOT_FILES, validate_repository


def test_required_root_files_exist(repository_copy: Path) -> None:
    assert all((repository_copy / path).is_file() for path in REQUIRED_ROOT_FILES)


def test_cli_returns_nonzero_for_invalid_fixture(repository_copy: Path) -> None:
    (repository_copy / "AGENTS.md").unlink()
    assert main(["validate", "--root", str(repository_copy)]) != 0


def test_bootstrapped_repository_validates(repository_copy: Path) -> None:
    assert not validate_repository(repository_copy, strict=True).errors
