# thingery CI/CD

This document describes the continuous integration and delivery pipeline
for **thingery**.

## Overview

thingery uses **GitHub Actions** as its CI runner. The workflow file
lives at `.github/workflows/ci.yml` and runs on every push and pull
request targeting the `gamma` branch.

## Triggers

| Event          | Branches | Notes                                  |
|----------------|----------|----------------------------------------|
| `push`         | `gamma`  | Runs full pipeline against the commit. |
| `pull_request` | `gamma`  | Required status check before merge.    |

## Jobs

The pipeline runs on `ubuntu-latest` with Python 3.12 and consists of
the following sequential steps inside a single `test` job:

1. **Checkout** — `actions/checkout@v4` retrieves the source tree.
2. **Setup Python** — `actions/setup-python@v5` installs Python 3.12
   with pip caching enabled.
3. **Install** — installs the package in editable mode with dev extras
   (`pip install -e ".[dev]"`).
4. **Test** — runs `pytest tests/ -v` to validate the unit suite.
5. **Lint** — runs `ruff check thingery/` for code quality.
6. **Smoke import** — runs
   `python -c "import thingery; print(thingery.__version__)"` to verify
   the package imports cleanly.

## Local parity

To replicate the CI environment locally:

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest tests/ -v
ruff check thingery/
python -c "import thingery; print(thingery.__version__)"
```

## Audit gate

`Sasquatch` is run manually before a release. It evaluates the project
against the SB-stack `CODING_STANDARDS.md` across ~60 dimensions
(security, structure, maintainability, dependency strategy, etc.).
A score of **>= 95%** is required to tag a release.

```bash
PYTHONPATH=...:$TASKAXN_PYTHONPATH python -m sasquatch.cli analyze \
    -p . --agent m3rl1n --skip-pii-secrets --json -o /tmp/thingery_audit.json
```

## Release process

Releases are cut from `gamma` once CI is green and the audit gate
passes.

1. Bump version in `pyproject.toml` (semver — minor for new
   features, patch for fixes).
2. Update `CHANGES.md` with the version, date, and notable changes.
3. Tag the commit: `git tag -a vX.Y.Z -m "Release vX.Y.Z"`.
4. Push the tag: `git push origin vX.Y.Z`.
5. Build & publish:
   `python -m sasquatch.cli build wheel -p .` then
   `python -m sasquatch.cli build sdist -p .` and finally
   `twine upload dist/*`.

## Future work

- [ ] Pin Python version matrix (3.10 / 3.11 / 3.12) and run across.
- [ ] Add a release job that builds wheels and attaches them to the
      GitHub release automatically.
- [ ] Surface the Sasquatch audit score as a CI status check.
