# Verification

## Commands and results

- `python -m pip install -e '.[dev]'`: package and development dependencies installed.
- `make format`: formatted Python and applied Ruff fixes.
- `make all`: Ruff lint/format check passed; mypy passed for 11 source files; 10 pytest tests passed; strict repository validation reported zero errors; strict MkDocs build passed.
- `python -m pre_commit run --all-files`: configured hooks passed for files visible before staging; rerun after staging.

## Manual and source checks

- Compared the original `main:README.md` with `manuscript/prospectus.md`; they are byte-for-byte identical.
- Confirmed `LICENSE` has no diff.
- Used only the preserved prospectus as the source for experimental-arm descriptions; no external scientific source was consulted.

## Failures and unverified items

- Initial `make all` runs exposed line formatting, missing typing marker/stubs, and MkDocs navigation warnings; each was corrected and the full suite rerun.
- GitHub Actions execution and external repository settings cannot be verified locally.
- Branch publication and draft PR creation are pending: `git push` requested interactive HTTPS credentials, and the required `gh` CLI is not installed.
