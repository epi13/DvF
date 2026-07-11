from __future__ import annotations

import json
from pathlib import Path

from jsonschema import Draft202012Validator


def test_raw_data_is_not_a_released_result(repository_copy: Path) -> None:
    raw = repository_copy / "data/raw/example.bin"
    raw.write_bytes(b"observation")
    released = repository_copy / "results/released"
    assert raw.parent != released
    assert not (released / raw.name).exists()


def test_experiment_run_type_must_be_declared(repository_copy: Path) -> None:
    schema = json.loads(
        (repository_copy / "schemas/experiment-run.schema.json").read_text(encoding="utf-8")
    )
    required = {key: "unknown" for key in schema["required"]}
    required.pop("run_type")
    errors = list(Draft202012Validator(schema).iter_errors(required))
    assert any("run_type" in error.message for error in errors)
