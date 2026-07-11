# ADR-0001: Repository architecture

- Status: accepted
- Date: 2026-07-11

## Context

The repository began as one prospectus. Collaborative research needs separations among scholarship, formal records, experiments, software, data, results, prompts, and agent activity without implying that proposed research is complete.

## Options considered

Retain a document-only repository; organize by academic chapter; or adopt linked, purpose-specific directories with machine-validated records.

## Decision

Adopt the purpose-specific architecture documented in the root README. Preserve the original prospectus, keep one claim or assumption per file, distinguish raw data from released results, and maintain parallel provenance for experiment and agent runs. Use a small Python validator and MkDocs site.

## Consequences

The structure adds process overhead but makes assumptions, provenance, handoffs, and reproducibility auditable. Schemas can evolve through reviewed records. Empty scientific records are not fabricated merely to populate the structure.

## Revisit when

Real data volume, publication tooling, multi-repository deployment, or contributor experience demonstrates a concrete limitation.
