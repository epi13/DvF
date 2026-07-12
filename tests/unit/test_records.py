from __future__ import annotations

from pathlib import Path

from dvf.validation.repository import validate_repository


def test_malformed_yaml_is_rejected(repository_copy: Path) -> None:
    (repository_copy / "configs/default.yml").write_text("broken: [\n", encoding="utf-8")
    assert any(
        "malformed YAML" in item.text for item in validate_repository(repository_copy).errors
    )


def test_duplicate_record_ids_are_rejected(repository_copy: Path) -> None:
    content = "---\nid: C-DUP\nrelated_assumptions: [A-1]\n---\n# Claim\n"
    claims = repository_copy / "research/claims"
    (claims / "one.md").write_text(content, encoding="utf-8")
    (claims / "two.md").write_text(content, encoding="utf-8")
    assert any(
        "duplicate identifier" in item.text for item in validate_repository(repository_copy).errors
    )


def test_claim_missing_assumptions_is_flagged(repository_copy: Path) -> None:
    path = repository_copy / "research/claims/C-NO-ASSUMPTION.md"
    path.write_text("---\nid: C-NO-ASSUMPTION\nrelated_assumptions: []\n---\n", encoding="utf-8")
    assert any(
        "at least one assumption" in item.text
        for item in validate_repository(repository_copy).errors
    )
