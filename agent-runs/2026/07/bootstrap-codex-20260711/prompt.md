# Task prompt

# Codex Task: Bootstrap DvF as a Collaborative, Reproducible, AI-Assisted Research Project

You are working in the GitHub repository:

`epi13/DvF`

## Objective

Transform the repository from a single-document starting point into a well-organized, collaborative research project for investigating determinism, predetermination, randomness, constrained openness, operational indeterminacy, and testable distinctions among them.

The project must support:

* philosophical and conceptual research;
* literature review and source tracking;
* formal claims, assumptions, and hypotheses;
* computational simulations;
* experimental protocols;
* statistical analysis;
* reproducible results;
* human contributions;
* AI-assisted contributions from multiple agents and providers;
* transparent provenance and handoffs between agents;
* eventual dissertation or publication development.

This is a **repository bootstrap task**, not an invitation to rewrite the project’s thesis or claim that its research question has been solved.

Implement the structure, documentation, validation tools, templates, and collaboration infrastructure described below.

---

# 1. Working rules

## Preserve existing work

The current `README.md` contains the project’s full prospectus.

Before shortening or replacing the root README:

1. Copy the complete existing prospectus into:

   `manuscript/prospectus.md`

2. Preserve its substantive content.

3. Do not silently alter the thesis, conclusions, citations, or philosophical claims.

4. Minor Markdown repairs may be made only when they do not change meaning.

5. Record any formatting repairs in the pull request description.

Replace the root `README.md` with a concise project landing page that links to the preserved prospectus.

Keep the existing Apache 2.0 `LICENSE` unchanged. Do not change the project license during this task.

## Work through a branch and pull request

Do not commit directly to `main`.

Use a branch such as:

`codex/bootstrap-collaborative-research`

Create logical commits and open a draft pull request titled:

`Bootstrap collaborative research and agent workflow`

The pull request must summarize:

* the resulting file structure;
* collaboration features added;
* agent-provenance features added;
* validation performed;
* design decisions made;
* unresolved decisions;
* recommended follow-up issues.

## Do not fabricate research

Do not invent:

* experimental data;
* completed trials;
* literature citations;
* DOI values;
* statistical results;
* peer review;
* institutional affiliations;
* funding;
* collaborators;
* model versions that were not actually used;
* claims of proof or falsification.

Use clearly labeled placeholders where future research is required.

---

# 2. Project architecture

Create the following structure. Small adjustments are permitted when technically justified, but retain the separation among scholarship, research records, experiments, software, data, results, prompts, and agent activity.

```text
DvF/
├── AGENTS.md
├── README.md
├── CONTRIBUTING.md
├── GOVERNANCE.md
├── CODE_OF_CONDUCT.md
├── ROADMAP.md
├── CHANGELOG.md
├── CITATION.cff
├── LICENSE
├── .editorconfig
├── .gitignore
├── .pre-commit-config.yaml
├── Makefile
├── pyproject.toml
├── mkdocs.yml
│
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── research-question.yml
│   │   ├── claim-or-hypothesis.yml
│   │   ├── experiment-proposal.yml
│   │   ├── replication.yml
│   │   ├── software-bug.yml
│   │   ├── documentation.yml
│   │   ├── agent-contribution.yml
│   │   └── config.yml
│   ├── PULL_REQUEST_TEMPLATE.md
│   ├── dependabot.yml
│   └── workflows/
│       ├── ci.yml
│       └── docs.yml
│
├── docs/
│   ├── index.md
│   ├── project-charter.md
│   ├── terminology.md
│   ├── methodology/
│   │   ├── constraint-first-method.md
│   │   ├── assumption-indexing.md
│   │   ├── falsifiability.md
│   │   ├── epistemic-classification.md
│   │   └── reproducibility.md
│   ├── collaboration/
│   │   ├── workflow.md
│   │   ├── labels.md
│   │   ├── review-guide.md
│   │   └── conflict-and-disagreement.md
│   ├── agents/
│   │   ├── interaction-protocol.md
│   │   ├── provenance-standard.md
│   │   ├── handoff-protocol.md
│   │   ├── evaluation-rubric.md
│   │   └── privacy-and-reasoning.md
│   ├── experiments/
│   │   ├── overview.md
│   │   ├── preregistration.md
│   │   ├── data-management.md
│   │   └── safety-and-ethics.md
│   └── decisions/
│       ├── README.md
│       └── ADR-0001-repository-architecture.md
│
├── manuscript/
│   ├── README.md
│   ├── prospectus.md
│   ├── outline.md
│   ├── chapters/
│   │   ├── 01-false-binary.md
│   │   ├── 02-determinism-decomposed.md
│   │   ├── 03-constraint-without-selection.md
│   │   ├── 04-epistemic-limit-of-repetition.md
│   │   ├── 05-computers-as-verifiers.md
│   │   ├── 06-quantum-no-go-results.md
│   │   ├── 07-experimental-architecture.md
│   │   ├── 08-statistical-methodology.md
│   │   ├── 09-results.md
│   │   ├── 10-surviving-models.md
│   │   └── 11-metaphysical-restraint.md
│   ├── appendices/
│   │   └── README.md
│   ├── figures/
│   │   └── README.md
│   ├── tables/
│   │   └── README.md
│   └── bibliography/
│       ├── references.bib
│       └── README.md
│
├── research/
│   ├── README.md
│   ├── questions/
│   │   ├── README.md
│   │   └── TEMPLATE.md
│   ├── claims/
│   │   ├── README.md
│   │   └── TEMPLATE.md
│   ├── hypotheses/
│   │   ├── README.md
│   │   └── TEMPLATE.md
│   ├── assumptions/
│   │   ├── README.md
│   │   └── TEMPLATE.md
│   ├── evidence/
│   │   ├── README.md
│   │   └── TEMPLATE.md
│   └── literature/
│       ├── README.md
│       ├── evidence-matrix.csv
│       └── reading-notes/
│           └── TEMPLATE.md
│
├── experiments/
│   ├── README.md
│   ├── registry.yml
│   ├── templates/
│   │   ├── experiment-plan.yml
│   │   ├── preregistration.md
│   │   ├── run-manifest.yml
│   │   └── analysis-plan.md
│   ├── arm-a-prng/
│   │   └── README.md
│   ├── arm-b-chaotic-system/
│   │   └── README.md
│   ├── arm-c-physical-noise/
│   │   └── README.md
│   ├── arm-d-single-photon/
│   │   └── README.md
│   └── arm-e-bell-test/
│       └── README.md
│
├── src/
│   └── dvf/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── validation/
│       │   ├── __init__.py
│       │   ├── repository.py
│       │   ├── records.py
│       │   └── provenance.py
│       ├── simulations/
│       │   └── __init__.py
│       ├── prediction/
│       │   └── __init__.py
│       ├── statistics/
│       │   └── __init__.py
│       └── experiments/
│           └── __init__.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
│
├── schemas/
│   ├── claim.schema.json
│   ├── hypothesis.schema.json
│   ├── assumption.schema.json
│   ├── experiment.schema.json
│   ├── experiment-run.schema.json
│   └── agent-run.schema.json
│
├── configs/
│   ├── README.md
│   └── default.yml
│
├── data/
│   ├── README.md
│   ├── manifests/
│   │   └── README.md
│   ├── raw/
│   │   └── .gitkeep
│   ├── interim/
│   │   └── .gitkeep
│   ├── processed/
│   │   └── .gitkeep
│   └── external/
│       └── .gitkeep
│
├── results/
│   ├── README.md
│   ├── released/
│   │   └── README.md
│   └── local/
│       └── .gitkeep
│
├── notebooks/
│   └── README.md
│
├── scripts/
│   ├── validate_repository.py
│   ├── create_record.py
│   └── checksum_data.py
│
├── prompts/
│   ├── README.md
│   ├── templates/
│   │   ├── agent-task.md
│   │   ├── literature-review.md
│   │   ├── claim-analysis.md
│   │   ├── experiment-design.md
│   │   ├── replication-review.md
│   │   └── code-review.md
│   └── archive/
│       └── README.md
│
└── agent-runs/
    ├── README.md
    ├── TEMPLATE/
    │   ├── manifest.yml
    │   ├── prompt.md
    │   ├── response-summary.md
    │   ├── verification.md
    │   └── handoff.md
    └── registry.yml
```

Do not create empty directories without either a useful `README.md`, template, or required `.gitkeep`.

---

# 3. Root README

The new root `README.md` should be concise and welcoming.

Include:

1. Project name.
2. One-paragraph purpose.
3. Project status: early research and infrastructure stage.
4. A prominent link to `manuscript/prospectus.md`.
5. The core research question.
6. A brief explanation of constrained openness.
7. A statement that the project does not presume that metaphysical indeterminism has already been proven.
8. Main areas of contribution:

   * philosophy;
   * physics;
   * mathematics;
   * statistics;
   * experimental design;
   * software;
   * replication;
   * AI-assisted analysis.
9. Links to:

   * `CONTRIBUTING.md`;
   * `AGENTS.md`;
   * the documentation site;
   * the research registries;
   * the experimental arms.
10. Basic local setup and validation commands.
11. License information.
12. AI-transparency statement.

Use the following status language or something substantively equivalent:

> DvF is an open research project in its formative stage. The repository currently contains a prospectus, methodological framework, proposed experiments, and collaboration infrastructure. It does not yet contain completed physical experiments or evidence establishing metaphysical indeterminism.

---

# 4. Root AGENTS.md

Create `AGENTS.md` as the canonical instruction manual for every AI agent interacting with this repository.

It must be written so that an agent can enter the repository with no prior conversation history and understand:

* the project’s purpose;
* its epistemic standards;
* where information belongs;
* what it may change;
* how to document its work;
* how to collaborate with humans and other agents;
* what constitutes completion.

Include the following sections and rules.

## 4.1 Mission

State that the project investigates whether physical law determines unique outcomes or instead determines structured constraints within which outcomes occur.

The repository is intended to test model classes and assumptions—not to declare an unsupported metaphysical conclusion.

## 4.2 Required reading order

Before making substantive changes, agents must read:

1. `README.md`
2. `manuscript/prospectus.md`
3. `docs/project-charter.md`
4. `docs/terminology.md`
5. `docs/methodology/assumption-indexing.md`
6. `CONTRIBUTING.md`
7. the issue or task governing the proposed work
8. any local `README.md` in the directory being modified

## 4.3 Constraint-first reasoning method

Require agents to apply this sequence:

1. Identify hidden binaries or false dichotomies.
2. Separate bundled concepts.
3. Distinguish mathematical models from claims about reality.
4. Convert absolute questions into nested, testable hypotheses.
5. identify the assumptions required for each conclusion.
6. Compare the target phenomenon against deterministic imitations and controls.
7. State what the evidence cannot establish.
8. Preserve viable alternative explanations.
9. Propose observations that would distinguish competing models.
10. Use conclusions no stronger than the evidence and assumptions permit.

## 4.4 Epistemic classifications

Every substantive statement added by an agent should be identifiable as one of:

* **Definition**
* **Mathematical consequence**
* **Empirical observation**
* **Established experimental result**
* **Model-dependent conclusion**
* **Interpretive inference**
* **Working hypothesis**
* **Speculation**
* **Open question**

Agents must not blur these categories.

Require explicit language such as:

* “Under assumptions A and B…”
* “This excludes model class X, but not model class Y.”
* “This is an operational result rather than an unrestricted metaphysical conclusion.”
* “Failure to find a predictor is not proof that no predictor can exist.”

## 4.5 Terminology safeguards

Agents must keep the following distinctions explicit:

* determinism versus predetermination;
* determinism versus predictability;
* determinism versus computability;
* indeterminism versus randomness;
* randomness versus ignorance;
* probability versus arbitrariness;
* chaos versus indeterminism;
* local hidden variables versus all hidden variables;
* operational unpredictability versus metaphysical openness;
* measurement independence versus unrestricted free will;
* simulation behavior versus ontology.

Do not use “random,” “determined,” “proven,” “fundamental,” or “impossible” without defining the relevant sense.

## 4.6 Claim and assumption records

Substantive claims must be recorded under `research/claims/`.

Each claim record must contain:

* unique identifier;
* exact claim;
* classification;
* scope;
* assumptions;
* supporting evidence;
* challenging evidence;
* related claims;
* related hypotheses;
* falsification or revision conditions;
* current status;
* human contributor;
* AI contributor, when applicable;
* creation date;
* last review date.

Use one file per claim to reduce merge conflicts.

Assumptions must receive their own records under `research/assumptions/`.

A conclusion must link to the assumptions that make it possible.

## 4.7 Source and citation rules

Agents must:

* prefer primary sources for scientific and mathematical claims;
* use peer-reviewed or authoritative sources where possible;
* verify bibliographic metadata;
* include DOI, arXiv identifier, ISBN, or stable source information when available;
* never fabricate a citation;
* never cite a source the agent did not inspect;
* distinguish between a paper’s actual conclusion and the agent’s inference;
* record contradictory evidence;
* avoid treating abstracts, summaries, or search snippets as substitutes for the source;
* place citation records in `manuscript/bibliography/references.bib`;
* place reading notes in `research/literature/reading-notes/`.

A missing citation must be marked clearly as unresolved rather than invented.

## 4.8 AI provenance

Every substantial AI-assisted contribution must create an agent-run record under:

`agent-runs/YYYY/MM/<run-id>/`

Each record must contain:

### `manifest.yml`

Include:

* run ID;
* UTC timestamp;
* human operator, when known;
* agent provider;
* model name;
* model version or interface label, when known;
* issue or pull request;
* task description;
* input files;
* prompt files;
* tools used;
* files created;
* files modified;
* tests executed;
* claims created or modified;
* assumptions created or modified;
* experiment records affected;
* external sources consulted;
* output commit;
* known limitations;
* completion status.

Unknown metadata must be recorded as `unknown`, not guessed.

### `prompt.md`

Store the exact task prompt when it is safe and permitted.

Remove or replace:

* secrets;
* access tokens;
* private personal data;
* proprietary data;
* hidden system instructions;
* inaccessible private context.

Clearly mark any redactions.

### `response-summary.md`

Provide:

* concise description of work performed;
* key decisions;
* evidence used;
* alternatives considered;
* uncertainties;
* unresolved questions.

Do not request or store private chain-of-thought. Record a concise decision summary and evidentiary basis instead.

### `verification.md`

Record:

* commands run;
* test results;
* manual checks;
* source checks;
* failures;
* items not verified.

### `handoff.md`

Record:

* current project state;
* files changed;
* assumptions relied upon;
* unresolved problems;
* recommended next actions;
* warnings for the next agent.

## 4.9 Collaboration between agents

Agents must assume another human or AI contributor may continue their work.

Therefore:

* make small, reviewable changes;
* avoid unrelated refactoring;
* do not overwrite another contributor’s work without explanation;
* preserve alternative hypotheses;
* document disagreement instead of erasing it;
* use issues to coordinate overlapping work;
* create draft pull requests for incomplete work;
* include handoff information;
* link claims, assumptions, experiments, prompts, and agent runs;
* avoid unnecessary repository-wide formatting changes;
* avoid modifying generated or raw-data files manually.

When agents disagree, create or update a documented comparison rather than forcing false consensus.

## 4.10 Branch and pull-request rules

Agents must:

* work on a feature branch;
* reference an issue when practical;
* use descriptive commits;
* keep commits logically scoped;
* update relevant documentation;
* run validation before requesting review;
* disclose AI assistance;
* link the associated agent-run record;
* identify claims and assumptions affected;
* list tests and checks;
* describe limitations;
* avoid self-approving substantive scientific conclusions.

## 4.11 Data integrity

Treat `data/raw/` as immutable.

Agents must never:

* edit raw observations in place;
* delete inconvenient results;
* overwrite raw files with cleaned data;
* conceal exclusions;
* change seeds without recording them;
* present generated data as measured data;
* manually alter generated results without documenting the operation.

Derived files must identify:

* source data;
* producing script;
* configuration;
* software version;
* random seed, when relevant;
* timestamp;
* checksum.

Large datasets should not be committed directly without a documented storage decision.

## 4.12 Experiment rules

Before analyzing experimental results, agents must look for:

* hypothesis record;
* assumption records;
* preregistration;
* experiment configuration;
* planned exclusions;
* planned metrics;
* stopping rule;
* data manifest;
* run manifest.

Exploratory analysis must be labeled exploratory.

Confirmatory analysis must not be rewritten after results are known without creating a transparent amendment.

Negative and null results must be retained.

## 4.13 Software rules

Agents modifying Python code must:

* support the Python versions declared in `pyproject.toml`;
* use type hints for public functions;
* provide docstrings for nontrivial public APIs;
* add or update tests;
* avoid hidden global state;
* expose random seeds;
* separate data loading, analysis, and reporting;
* make outputs reproducible;
* avoid introducing unnecessary dependencies;
* use deterministic tests;
* handle malformed records with useful errors;
* avoid embedding secrets or machine-specific paths.

## 4.14 Notebook rules

Notebooks are for exploration and communication, not the sole source of an analysis.

A notebook used for a released result must:

* execute from a clean environment;
* identify its input data;
* identify its environment;
* have its reusable logic moved into `src/dvf/`;
* avoid hidden execution-order dependencies;
* produce no unexplained manual output.

## 4.15 Protected actions

Without explicit human authorization, agents must not:

* change the project license;
* rewrite the project’s central thesis;
* delete a research record;
* delete raw data;
* claim an experiment occurred;
* claim a hypothesis was proven;
* merge their own substantive scientific pull request;
* add credentials;
* publish personal information;
* make repository settings changes;
* rewrite Git history;
* force-push shared branches;
* conceal AI involvement;
* fabricate citations or test results.

## 4.16 Completion checklist

Every agent must finish with:

1. Summary of changes.
2. Files changed.
3. Claims or assumptions affected.
4. Tests and validation run.
5. Agent-run record.
6. Known limitations.
7. Unresolved questions.
8. Recommended next action.
9. Clean working tree or clear explanation of remaining changes.

---

# 5. Research record templates

Create practical Markdown templates.

## Claim template

Required fields:

```yaml
id:
title:
status: proposed
classification:
created:
last_reviewed:
human_contributors: []
ai_contributors: []
related_questions: []
related_hypotheses: []
related_assumptions: []
supporting_sources: []
challenging_sources: []
```

Required sections:

* Claim
* Scope
* Classification
* Assumptions
* Supporting evidence
* Challenging evidence
* Competing explanations
* Testability
* Revision or rejection conditions
* Current assessment
* Provenance

## Hypothesis template

Include:

* hypothesis;
* null or comparison hypothesis;
* target model class;
* assumptions;
* predicted observations;
* prohibited observations;
* independent variables;
* dependent variables;
* controls;
* confounders;
* analysis plan;
* falsification conditions;
* status;
* provenance.

## Assumption template

Include:

* assumption statement;
* type;
* reason required;
* conclusions depending on it;
* ways it might fail;
* tests or sensitivity analyses;
* alternatives;
* status;
* provenance.

## Evidence template

Include:

* source;
* evidence type;
* affected claim;
* direction of evidence;
* direct quotation limited to what is necessary;
* paraphrased result;
* assumptions;
* methodological limitations;
* replication status;
* agent interpretation;
* reviewer status.

---

# 6. Experiment structure

Create the five experimental-arm READMEs using the prospectus as their source.

Each arm README should include:

* purpose;
* model class being tested;
* known or assumed status;
* inputs;
* outputs;
* controls;
* expected observations;
* possible confounders;
* what a positive result would mean;
* what a negative result would mean;
* what the experiment cannot establish;
* required equipment or software;
* current implementation status;
* related hypotheses;
* related assumptions;
* planned next steps.

The arms are:

* Arm A: seeded pseudorandom generator;
* Arm B: chaotic classical system;
* Arm C: physical noise;
* Arm D: single-photon beam splitter;
* Arm E: Bell-test or imported Bell-test data analysis.

Do not imply that physical laboratory equipment currently exists.

For laboratory-dependent arms, distinguish among:

* conceptual design;
* simulation;
* analysis of published data;
* analysis of externally supplied data;
* future original physical experiment.

---

# 7. Agent-run schema

Create `schemas/agent-run.schema.json`.

It must validate at least:

* `run_id`;
* `timestamp_utc`;
* `task`;
* `status`;
* `agent`;
* `inputs`;
* `outputs`;
* `tools`;
* `verification`;
* `limitations`;
* `handoff`.

Allow provider and model fields to be `unknown`.

Do not require contributors to expose hidden reasoning.

Create one example bootstrap run record for this Codex task under the correct dated directory. Populate only information actually known during execution.

---

# 8. Experiment-run schema

Create `schemas/experiment-run.schema.json`.

Include fields for:

* experiment ID;
* run ID;
* hypothesis IDs;
* assumption IDs;
* preregistration commit;
* UTC timestamp;
* operator;
* apparatus or simulator;
* software version;
* configuration file;
* random seeds;
* input data;
* output data;
* checksums;
* exclusion criteria;
* deviations from protocol;
* analysis status;
* result status;
* limitations;
* provenance.

The schema must distinguish:

* simulated;
* physical;
* imported;
* synthetic;
* demonstration-only data.

---

# 9. Python scaffold

Use a minimal Python-first toolchain.

Do not implement speculative scientific models during this bootstrap unless needed for a small validation example.

## Package requirements

Create a package named `dvf`.

Provide a CLI that supports:

```bash
python -m dvf validate
python -m dvf validate --strict
```

Validation should inspect:

* required root files;
* research-record front matter;
* experiment registry;
* agent-run manifests;
* broken internal file references where practical;
* malformed YAML or JSON;
* records missing identifiers;
* duplicate identifiers;
* experiment records without linked hypotheses or assumptions;
* AI-assisted pull-request records without agent-run metadata, where detectable.

The validator should return a nonzero exit code on failure.

## Development dependencies

Use a modest toolchain such as:

* pytest;
* ruff;
* mypy;
* PyYAML;
* jsonschema;
* pre-commit;
* MkDocs.

Avoid adding scientific dependencies until an actual analysis requires them.

## Commands

Create a `Makefile` with:

```text
make setup
make format
make lint
make typecheck
make test
make validate
make docs
make all
```

Ensure the commands work or clearly document any intentionally deferred command.

---

# 10. GitHub collaboration infrastructure

## Pull-request template

The PR template must ask for:

* purpose;
* change type;
* related issue;
* summary;
* files or areas affected;
* research questions affected;
* claims affected;
* assumptions affected;
* experiments affected;
* sources added;
* evidence for the change;
* alternative explanations;
* tests performed;
* reproducibility information;
* AI assistance disclosure;
* agent-run link;
* limitations;
* reviewer focus;
* completion checklist.

## Issue templates

Create forms for:

### Research question

Ask for:

* precise question;
* why it matters;
* bundled concepts;
* current assumptions;
* possible tests;
* relevant disciplines.

### Claim or hypothesis

Ask for:

* exact claim;
* classification;
* assumptions;
* predicted evidence;
* contradictory evidence;
* falsification conditions.

### Experiment proposal

Ask for:

* target hypothesis;
* target model class;
* controls;
* variables;
* confounders;
* analysis plan;
* required data or equipment;
* preregistration plan;
* safety and ethics concerns.

### Replication

Ask for:

* original claim or result;
* source;
* reproduction target;
* software and data availability;
* deviations;
* success criteria.

### Agent contribution

Ask for:

* agent provider;
* model or interface label;
* human operator;
* task;
* prompts available;
* tools used;
* files produced;
* verification;
* limitations;
* run-record location.

Never require private chain-of-thought.

## Suggested labels

Document recommended labels in `docs/collaboration/labels.md`.

Include categories such as:

```text
area:philosophy
area:physics
area:mathematics
area:statistics
area:experiment
area:software
area:documentation
kind:question
kind:claim
kind:hypothesis
kind:assumption
kind:replication
kind:negative-result
status:needs-triage
status:needs-evidence
status:needs-review
status:blocked
epistemic:established
epistemic:model-dependent
epistemic:interpretive
epistemic:speculative
ai-assisted
human-authored
good-first-issue
help-wanted
```

Do not assume these labels have been created in repository settings.

---

# 11. Governance

Create `GOVERNANCE.md`.

Include:

* open contribution policy;
* maintainer responsibility;
* review expectations;
* how scientific disagreement is documented;
* how architecture decisions are recorded;
* how claims change status;
* how experimental results are accepted;
* how corrections and retractions are handled;
* disclosure of conflicts of interest;
* disclosure of AI assistance;
* prohibition against using AI volume as a substitute for evidence;
* a process for appealing a rejected contribution;
* a process for revisiting old decisions.

Require important repository decisions to use Architecture or Research Decision Records under `docs/decisions/`.

The first decision record should explain the repository architecture created in this task.

---

# 12. Contribution guide

Create `CONTRIBUTING.md`.

Provide separate paths for:

* correcting documentation;
* adding a source;
* proposing a research question;
* adding or challenging a claim;
* identifying an assumption;
* proposing an experiment;
* contributing a simulation;
* reproducing an analysis;
* submitting a negative result;
* contributing AI-assisted work;
* reviewing a pull request.

Include setup commands and the required validation workflow.

Make clear that disagreement is acceptable when it is precise, evidence-based, and documented.

---

# 13. Data and results policy

Configure `.gitignore` so that:

* raw datasets are ignored by default except documentation and `.gitkeep`;
* local generated results are ignored;
* virtual environments are ignored;
* caches and build output are ignored;
* notebook checkpoints are ignored;
* secrets and environment files are ignored;
* coverage output is ignored;
* editor and operating-system artifacts are ignored.

Do not ignore:

* schemas;
* manifests;
* checksums;
* released small datasets intentionally committed;
* released result summaries;
* templates;
* agent-run records.

Explain in `data/README.md`:

* where raw data belongs;
* how checksums are recorded;
* why raw data is immutable;
* how externally sourced data is cited;
* when Git LFS, DVC, Zenodo, or another archival system might later be considered;
* that no storage platform has yet been selected unless actually configured.

Explain in `results/README.md`:

* generated local results;
* released results;
* required provenance;
* distinction between exploratory and confirmatory outputs.

---

# 14. Documentation site

Configure MkDocs so the major documentation can be navigated.

At minimum include:

* Home
* Project charter
* Terminology
* Methodology
* Research workflow
* Experiments
* Agent interaction
* Provenance
* Contributing
* Governance
* Decision records

The documentation build must succeed in CI.

Do not duplicate the entire manuscript into the documentation navigation unless it adds value.

---

# 15. Continuous integration

Create GitHub Actions that run on pull requests and pushes to `main`.

The CI workflow should:

1. Check out the repository.
2. Set up supported Python versions.
3. Install the package and development dependencies.
4. Run Ruff.
5. Run mypy.
6. Run pytest.
7. Run the repository validator in strict mode.
8. Build the documentation in strict mode.

The workflow must not:

* push automatic commits;
* rewrite contributor files;
* publish results;
* expose secrets;
* claim scientific validation merely because software tests pass.

Use caching only when it remains straightforward and reliable.

---

# 16. Initial automated tests

Add tests covering at least:

* required root files exist;
* malformed YAML is rejected;
* duplicate record IDs are rejected;
* claim records missing assumptions are flagged;
* agent runs missing verification are rejected;
* unknown model identity is accepted when recorded as `unknown`;
* raw-data directories are not treated as released results;
* experiment-run type must be declared;
* repository validation returns nonzero on invalid fixtures;
* repository validation succeeds on the bootstrapped repository.

---

# 17. Project roadmap

Create a roadmap with phases.

## Phase 0 — Repository foundation

* structure;
* governance;
* agent protocol;
* schemas;
* validation;
* documentation;
* contribution templates.

## Phase 1 — Conceptual formalization

* terminology;
* formal constraint-selection model;
* determinism taxonomy;
* assumption ledger;
* claim registry.

## Phase 2 — Literature and no-go theorem review

* Bell;
* CHSH;
* Kochen–Specker;
* PBR;
* predictive-completeness results;
* superdeterminism;
* Bohmian mechanics;
* Everettian interpretations;
* objective-collapse approaches;
* retrocausal models.

Do not populate this phase with fabricated references.

## Phase 3 — Deterministic controls

* PRNG arm;
* chaotic-system simulation;
* adversarial prediction framework.

## Phase 4 — Physical-noise and photon-data analysis

* imported datasets;
* apparatus-bias tests;
* predictor benchmarking;
* leakage controls.

## Phase 5 — Bell and contextuality analysis

* published-data replication;
* conditional min-entropy;
* assumption sensitivity.

## Phase 6 — Original experimental work

Mark this as dependent on expertise, equipment, safety review, funding, and experimental partners.

## Phase 7 — Dissertation and publication

* manuscript integration;
* peer review;
* archival release;
* reproducibility package.

---

# 18. Quality standard

The bootstrap is complete only when:

* the existing prospectus is preserved;
* the new README is concise and accurate;
* `AGENTS.md` is complete enough for an unfamiliar agent;
* collaboration documents agree with one another;
* templates are usable rather than empty;
* schemas are valid;
* the CLI validator works;
* tests pass;
* linting passes;
* type checking passes;
* documentation builds;
* CI files are syntactically valid;
* no fake data or fake citations exist;
* an agent-run record documents this bootstrap;
* the draft pull request explains all important decisions.

Where full implementation is not practical, create an explicit issue or TODO with:

* scope;
* reason for deferral;
* acceptance criteria;
* dependencies.

Do not leave ambiguous placeholder text such as “add more later.”

---

# 19. Final response

After implementing the work, report:

1. Branch name.
2. Pull-request link or status.
3. Final tree summary.
4. Important files created.
5. Commands executed.
6. Test and documentation results.
7. Agent-run record location.
8. Design decisions.
9. Deferred work.
10. Any repository permissions or external settings that could not be changed.

Do not merely describe what should be created. Create and validate the repository scaffold.
