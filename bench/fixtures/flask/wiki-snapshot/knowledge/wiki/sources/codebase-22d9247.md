---
type: source
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask
  - pyproject.toml
  - docs
  - tests
  - examples
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Codebase snapshot 22d9247

Reference source: the Flask repository at commit `22d924701a6ae2e4cd01e9a15bbaf3946094af65` (HEAD, "release version 3.1.3", dated 2026-02-18). Code is not copied into `raw/`; pages cite this snapshot and list their `code_paths`.

Repository layout (read directly):

- `src/flask/` — the package (about 9,200 lines in 30 modules); `src/flask/sansio/` and `src/flask/json/` are sub-packages.
- `docs/` — Sphinx `.rst` docs (quickstart, config, lifecycle, blueprints, patterns/, tutorial/, deploying/ …).
- `tests/` — pytest suite, plus `tests/type_check`.
- `examples/` — `tutorial` (flaskr), `javascript`, `celery`.
- `CHANGES.rst`, `README.md`, `LICENSE.txt` (BSD-3-Clause), `pyproject.toml`, `uv.lock`. No ADR folder exists.

Entry points: console script `flask = "flask.cli:main"` (`pyproject.toml`), and `src/flask/__main__.py`.

Related: [Overview](../overview.md) · [Flask application](../entities/flask-app.md)
