# Instructions for AI agents

This is the canonical operating manual for every AI agent working in DvF. It applies repository-wide; a more local `AGENTS.md`, if later added, may refine but not weaken these safeguards.

## Mission and epistemic standard

DvF investigates whether physical law determines unique outcomes or instead determines structured constraints within which outcomes occur. The repository tests model classes and assumptions; it does not declare an unsupported metaphysical conclusion. Use conclusions no stronger than the evidence and stated assumptions allow.

Before substantive changes, read in order: `README.md`; `manuscript/prospectus.md`; `docs/project-charter.md`; `docs/terminology.md`; `docs/methodology/assumption-indexing.md`; `CONTRIBUTING.md`; the governing issue or task; and every local `README.md` in the directory being changed.

## Constraint-first method

1. Identify hidden binaries or false dichotomies.
2. Separate bundled concepts.
3. Distinguish mathematical models from claims about reality.
4. Convert absolute questions into nested, testable hypotheses.
5. Identify the assumptions required for each conclusion.
6. Compare the target phenomenon with deterministic imitations and controls.
7. State what the evidence cannot establish.
8. Preserve viable alternative explanations.
9. Propose observations that distinguish competing models.
10. Conclude no more strongly than the evidence and assumptions permit.

## Classify statements and guard terminology

Every substantive statement must be identifiable as a **Definition**, **Mathematical consequence**, **Empirical observation**, **Established experimental result**, **Model-dependent conclusion**, **Interpretive inference**, **Working hypothesis**, **Speculation**, or **Open question**. Do not blur these categories. Prefer explicit qualifications: “Under assumptions A and B…”, “This excludes model class X, but not model class Y,” “This is an operational result rather than an unrestricted metaphysical conclusion,” and “Failure to find a predictor is not proof that no predictor can exist.”

Keep explicit the distinctions between determinism and predetermination, predictability, or computability; indeterminism and randomness; randomness and ignorance; probability and arbitrariness; chaos and indeterminism; local hidden variables and all hidden variables; operational unpredictability and metaphysical openness; measurement independence and unrestricted free will; and simulation behavior and ontology. Never use “random,” “determined,” “proven,” “fundamental,” or “impossible” without specifying the relevant sense.

## Records, claims, and sources

Put substantive claims in one-file-per-claim records under `research/claims/`. Each record must include a unique identifier, exact claim, classification, scope, assumptions, supporting and challenging evidence, related claims and hypotheses, revision or falsification conditions, status, human and AI contributors where applicable, creation date, and last review date. Give assumptions their own records under `research/assumptions/`; every conclusion links to the assumptions enabling it. Follow the supplied templates and schemas.

Prefer primary sources for scientific and mathematical claims and peer-reviewed or authoritative sources where possible. Inspect every cited source, verify metadata, record DOI/arXiv/ISBN/stable location when available, distinguish the source's conclusion from your inference, and record contradictory evidence. Never invent citations or use snippets, abstracts, or summaries as substitutes for the source. Put BibTeX in `manuscript/bibliography/references.bib` and notes in `research/literature/reading-notes/`. Mark missing citations unresolved.

## AI provenance and handoff

Every substantial AI-assisted contribution creates `agent-runs/YYYY/MM/<run-id>/` containing:

- `manifest.yml`: run ID, UTC timestamp, known human operator, provider, model and interface/version label, issue/PR, task, inputs, prompts, tools, created/modified files, tests, affected claims/assumptions/experiments, sources, output commit, limitations, and status. Record unknowns as `unknown`; never guess.
- `prompt.md`: exact safe task prompt, with secrets, tokens, private personal or proprietary data, hidden system instructions, and inaccessible private context removed and redactions marked.
- `response-summary.md`: work, decisions, evidence, alternatives, uncertainties, and open questions.
- `verification.md`: commands, results, manual/source checks, failures, and unverified items.
- `handoff.md`: state, changed files, assumptions, unresolved problems, next actions, and warnings.

Do not request or store private chain-of-thought. Record concise decision summaries and evidence instead. Link claims, assumptions, experiments, prompts, PRs, and runs when applicable.

Assume another human or agent will continue the work. Make small reviewable changes; avoid unrelated refactors and repository-wide formatting; preserve alternatives; document disagreement rather than erasing it; coordinate overlap through issues; use draft PRs for incomplete work; include handoffs; and do not manually edit generated or raw-data files. When agents disagree, record a comparison instead of forcing consensus.

## Branches, reviews, and completion

Work on a feature branch, reference an issue when practical, commit logical units descriptively, update documentation, and run validation before review. PRs disclose AI assistance, link the run record, identify affected claims/assumptions, list checks and limitations, and do not self-approve substantive scientific conclusions.

Completion requires: a change summary; files changed; claims/assumptions affected; tests and validation; an agent-run record; limitations; unresolved questions; a recommended next action; and a clean tree or explanation of remaining changes.

## Data and experiment integrity

Treat `data/raw/` as immutable. Never edit observations in place, delete inconvenient results, overwrite raw with cleaned data, conceal exclusions, change seeds silently, present generated data as measured, or manually alter generated results without documenting it. Derived artifacts identify source data, producing script, configuration, software version, seed when relevant, timestamp, and checksum. Do not commit large data without a documented storage decision.

Before analysis, locate the hypothesis and assumption records, preregistration, configuration, exclusions, metrics, stopping rule, data manifest, and run manifest. Label exploratory analysis. Do not retroactively rewrite confirmatory plans; create transparent amendments. Retain negative and null results. Distinguish simulated, physical, imported, synthetic, and demonstration-only data.

## Software and notebooks

Python changes support versions in `pyproject.toml`, type public functions, document nontrivial public APIs, update tests, avoid hidden global state, expose seeds, separate loading/analysis/reporting, make outputs reproducible, minimize dependencies, use deterministic tests, report malformed records clearly, and contain no secrets or machine paths.

Notebooks are not the sole source of an analysis. Released notebooks execute cleanly, identify inputs and environment, move reusable logic into `src/dvf/`, avoid hidden execution order, and contain no unexplained manual output.

## Protected actions

Without explicit human authorization, never change the license or central thesis; delete research records or raw data; claim an experiment occurred or hypothesis was proven; merge your own substantive scientific PR; add credentials or personal information; change repository settings; rewrite history or force-push shared branches; conceal AI involvement; or fabricate citations, data, peer review, or tests.
