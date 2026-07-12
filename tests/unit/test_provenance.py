from __future__ import annotations

import json
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

from dvf.validation.repository import validate_repository


def test_agent_run_missing_verification_is_rejected(repository_copy: Path) -> None:
    path = repository_copy / "agent-runs/2026/07/bootstrap-codex-20260711/manifest.yml"
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    del data["verification"]
    path.write_text(yaml.safe_dump(data), encoding="utf-8")
    assert any("verification" in item.text for item in validate_repository(repository_copy).errors)


def test_unknown_model_identity_is_accepted(repository_copy: Path) -> None:
    schema = json.loads(
        (repository_copy / "schemas/agent-run.schema.json").read_text(encoding="utf-8")
    )
    manifest = yaml.safe_load(
        (repository_copy / "agent-runs/2026/07/bootstrap-codex-20260711/manifest.yml").read_text(
            encoding="utf-8"
        )
    )
    manifest["agent"] = {"provider": "unknown", "model": "unknown"}
    assert not list(Draft202012Validator(schema).iter_errors(manifest))
