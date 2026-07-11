# Contributing to DvF

DvF welcomes precise, evidence-based disagreement. Document competing explanations and assumptions instead of seeking premature consensus. All contributors must follow the Code of Conduct and governance policy.

## Choose a contribution path

- **Documentation correction:** open a documentation issue or a focused PR; cite the authoritative basis for substantive corrections.
- **Source:** inspect the primary source, add verified BibTeX and a reading note, and link affected records.
- **Research question:** use the question template and identify bundled concepts, assumptions, and possible tests.
- **Claim or challenge:** create or revise one claim record and its linked assumption/evidence records; retain challenging evidence.
- **Assumption:** explain which conclusions depend on it and how sensitivity can be tested.
- **Experiment:** begin with a hypothesis, assumptions, proposal, controls, confounders, analysis plan, and preregistration.
- **Simulation:** expose seeds and configuration, separate reusable code from reporting, and add deterministic tests.
- **Reproduction:** identify target commit, environment, data, deviations, and success criteria.
- **Negative result:** preserve it with the same provenance as a positive result and explain scope.
- **AI-assisted work:** follow `AGENTS.md`, disclose assistance, and link a complete agent-run record. Do not include private chain-of-thought.
- **Review:** check epistemic classification, assumptions, sources, alternatives, reproducibility, tests, and scope; do not treat green CI as scientific validation.

## Workflow

Create a feature branch, use the relevant issue/template, make logical commits, and open a draft PR early when coordination helps. One record per file reduces conflicts. Never modify raw data in place.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
make format
make all
```

Before review, complete the PR checklist, link records and provenance, disclose limitations, and ensure `ruff`, `mypy`, `pytest`, strict repository validation, and strict MkDocs build pass.
