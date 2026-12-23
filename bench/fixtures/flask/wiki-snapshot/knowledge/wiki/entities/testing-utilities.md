---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/testing.py
  - tests/conftest.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Testing utilities

`src/flask/testing.py` ([source](../sources/codebase-22d9247.md)) defines `EnvironBuilder` (extends `werkzeug.test.EnvironBuilder`), `FlaskClient(Client)` and `FlaskCliRunner(CliRunner)`. `Flask.test_client()` and `Flask.test_cli_runner()` return the last two (`app.py`).

The project's own suite lives in `tests/` and is configured with `testpaths = ["tests"]`; tox environments run pytest on latest, minimum and development dependency versions (`pyproject.toml`). `tests/conftest.py` was listed but not read.
