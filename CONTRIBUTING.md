# Contributing to thingery

Thank you for your interest in contributing to **thingery**!

## Development Setup

```bash
git clone https://github.com/solubrew/thingery.git
cd thingery
pip install -e ".[dev]"
```

Runtime dependencies: `click`, `pyyaml`. Development tools: `pytest`,
`pytest-cov`, `ruff`, `mkdocs`, `mkdocstrings`.

## Code Style

- Python 3.10+ syntax.
- Type annotations on every public function and method.
- Docstrings in Google style.
- Lint clean with `ruff check thingery/`.
- Test additions in `tests/unit/<module>TEST.py` (note the
  `*TEST.py` suffix — pytest is configured to discover that
  pattern alongside `test_*.py`).

## Running Tests

```bash
pytest tests/ -v
```

Tests live under `tests/unit/`. Existing tests cover the periodic
table loader (`tests/unit/test_elements.py`). New modules should
land alongside their existing test file or get a fresh
`*TEST.py` companion.

## Submitting Changes

1. Branch off `gamma`.
2. Write the failing test first (RED).
3. Implement the feature (GREEN).
4. Run `ruff check thingery/` and `pytest tests/ -v` until both are
   clean.
5. Update `CHANGES.md` with a one-line note under "Unreleased".
6. Commit with a Conventional Commits-style message
   (`feat:`, `fix:`, `chore:`, etc.).
7. Push to your fork and open a pull request against `gamma`.

## Release Process

See [CI_CD.md](CI_CD.md) for the full release checklist. Short
version: bump version in `pyproject.toml`, update `CHANGES.md`,
tag the commit, push the tag, then `twine upload dist/*`.

## Code of Conduct

Be kind. Be patient. We are all here to make reference data better.
