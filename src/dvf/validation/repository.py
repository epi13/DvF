"""Whole-repository validation."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml
from jsonschema import Draft202012Validator

from dvf.validation.provenance import validate_agent_manifest
from dvf.validation.records import read_front_matter

REQUIRED_ROOT_FILES = (
    "AGENTS.md",
    "README.md",
    "CONTRIBUTING.md",
    "GOVERNANCE.md",
    "CODE_OF_CONDUCT.md",
    "ROADMAP.md",
    "CHANGELOG.md",
    "CITATION.cff",
    "LICENSE",
    "pyproject.toml",
    "mkdocs.yml",
)
RECORD_DIRS = ("claims", "hypotheses", "assumptions", "evidence", "questions")
LINK_RE = re.compile(r"(?<!!)\[[^]]+\]\((?!https?://|mailto:|#)([^)#]+)(?:#[^)]+)?\)")


@dataclass(frozen=True)
class ValidationMessage:
    """One validator finding."""

    level: str
    path: str
    text: str


@dataclass
class ValidationReport:
    """Accumulated validation findings."""

    messages: list[ValidationMessage] = field(default_factory=list)

    @property
    def errors(self) -> list[ValidationMessage]:
        """Return error-level findings."""
        return [message for message in self.messages if message.level == "error"]

    def add(self, level: str, path: Path | str, text: str) -> None:
        """Add a finding."""
        self.messages.append(ValidationMessage(level, str(path), text))


def _load_yaml(path: Path, report: ValidationReport) -> Any:
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError) as error:
        report.add("error", path, f"malformed YAML: {error}")
        return None


def _validate_records(root: Path, report: ValidationReport) -> None:
    identifiers: dict[str, Path] = {}
    for directory in RECORD_DIRS:
        for path in sorted((root / "research" / directory).glob("*.md")):
            if path.name in {"README.md", "TEMPLATE.md"}:
                continue
            try:
                record = read_front_matter(path)
            except ValueError as error:
                report.add("error", path, str(error))
                continue
            identifier = record.get("id")
            if not isinstance(identifier, str) or not identifier.strip():
                report.add("error", path, "record is missing a non-empty identifier")
            elif identifier in identifiers:
                report.add(
                    "error",
                    path,
                    f"duplicate identifier {identifier!r} (also {identifiers[identifier]})",
                )
            else:
                identifiers[identifier] = path
            if directory == "claims" and not record.get("related_assumptions"):
                report.add("error", path, "claim must link at least one assumption")


def _validate_experiments(root: Path, report: ValidationReport) -> None:
    path = root / "experiments" / "registry.yml"
    data = _load_yaml(path, report)
    if not isinstance(data, dict) or not isinstance(data.get("experiments"), list):
        report.add("error", path, "registry must contain an experiments list")
        return
    ids: set[str] = set()
    for entry in data["experiments"]:
        if not isinstance(entry, dict) or not entry.get("id"):
            report.add("error", path, "each experiment requires an id")
            continue
        if entry["id"] in ids:
            report.add("error", path, f"duplicate experiment id {entry['id']!r}")
        ids.add(entry["id"])
        if not entry.get("hypotheses") or not entry.get("assumptions"):
            report.add(
                "error",
                path,
                f"experiment {entry['id']!r} requires linked hypotheses and assumptions",
            )


def _validate_agent_runs(root: Path, report: ValidationReport) -> None:
    schema = root / "schemas" / "agent-run.schema.json"
    for path in sorted(
        (root / "agent-runs").glob("[0-9][0-9][0-9][0-9]/[0-9][0-9]/*/manifest.yml")
    ):
        for error in validate_agent_manifest(path, schema):
            report.add("error", path, error)
        for required in ("prompt.md", "response-summary.md", "verification.md", "handoff.md"):
            if not (path.parent / required).is_file():
                report.add("error", path.parent / required, "required agent-run file is missing")


def _validate_json_and_yaml(root: Path, report: ValidationReport) -> None:
    for path in sorted((root / "schemas").glob("*.json")):
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
        except Exception as error:  # schema validation raises several precise subclasses
            report.add("error", path, f"invalid JSON Schema: {error}")
    for path in (root / "configs" / "default.yml", root / "CITATION.cff"):
        _load_yaml(path, report)


def _validate_links(root: Path, report: ValidationReport, strict: bool) -> None:
    level = "error" if strict else "warning"
    ignored = {"site", ".venv", ".git"}
    for path in root.rglob("*.md"):
        if any(part in ignored for part in path.parts):
            continue
        for target in LINK_RE.findall(path.read_text(encoding="utf-8")):
            decoded = target.replace("%20", " ")
            if not (path.parent / decoded).resolve().exists():
                report.add(level, path, f"broken internal link: {target}")


def validate_repository(root: Path, *, strict: bool = False) -> ValidationReport:
    """Validate a DvF repository rooted at ``root``."""
    root = root.resolve()
    report = ValidationReport()
    for relative in REQUIRED_ROOT_FILES:
        if not (root / relative).is_file():
            report.add("error", relative, "required root file is missing")
    _validate_json_and_yaml(root, report)
    _validate_records(root, report)
    _validate_experiments(root, report)
    _validate_agent_runs(root, report)
    _validate_links(root, report, strict)
    return report
