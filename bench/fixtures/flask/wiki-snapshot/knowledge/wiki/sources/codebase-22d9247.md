---
type: source
sources: []
updated: 2026-12-22
code_paths:
  - src/flask
  - pyproject.toml
  - README.md
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Codebase at 22d9247

Reference source for the code map. The code is not copied into `raw/`; it is read from the repository at commit `22d924701a6ae2e4cd01e9a15bbaf3946094af65` ("release version 3.1.3").

## What was read

- `README.md`, `pyproject.toml` (name `Flask`, version 3.1.3, Python >=3.9, BSD-3-Clause, maintainer Pallets).
- All modules under `src/flask/` (line counts and class/function definitions; `app.py` `wsgi_app`, `signals.py`, `globals.py`, `sansio/README.md` read in full or in part).
- Directory listing of `docs/`, `examples/`, `tests/`, `.github/workflows/`.

Not read in depth: the bodies of most modules, `docs/*.rst`, `CHANGES.rst`, `tests/`, `examples/`. Pages built on them say so.

## Repository layout (verified from `git ls-files`)

- `src/flask/`: the package (about 9,200 lines of Python), with subpackages `json/` and `sansio/`; has `py.typed`.
- `tests/`: pytest suite (`testpaths = ["tests"]` in `pyproject.toml`).
- `docs/`: Sphinx documentation in reStructuredText (`.readthedocs.yaml` at root); includes `patterns/`, `tutorial/`, `deploying/`. No ADR or `decisions/` folder exists.
- `examples/`: `tutorial/` (flaskr blog), `javascript/`, `celery/`.
- `.github/workflows/`: `tests.yaml`, `pre-commit.yaml`, `publish.yaml`, `lock.yaml`.
- `CHANGES.rst` (changelog), `uv.lock`, `.pre-commit-config.yaml`, `.devcontainer/`.

## Entry points

- Console script `flask = "flask.cli:main"` (`pyproject.toml`).
- `src/flask/__main__.py` (3 lines) [inferred: runs the same CLI via `python -m flask`].
- WSGI: `Flask.__call__` delegates to `Flask.wsgi_app` (`src/flask/app.py`).

## Dependencies (`pyproject.toml`)

Runtime: blinker, click, itsdangerous, jinja2, markupsafe, werkzeug; importlib-metadata on Python <3.10. Optional extras: `async` (asgiref), `dotenv` (python-dotenv). Dev tooling groups: tests, typing (mypy, pyright), docs (sphinx), pre-commit, tox/tox-uv.

Pages derived from this source: [overview](../overview.md), [Flask application](../entities/flask-app.md), [Scaffold](../entities/scaffold.md), [Blueprint](../entities/blueprint.md), [CLI](../entities/flask-cli.md), [Config](../entities/config.md), [Sessions](../entities/sessions.md), [JSON provider](../entities/json-provider.md), [Request and Response](../entities/request-response.md), [Templating](../entities/templating.md), [Views](../entities/views.md), [Testing utilities](../entities/testing-utilities.md), [Request lifecycle](../concepts/request-lifecycle.md), [Contexts and proxies](../concepts/contexts-and-proxies.md), [Sansio split](../concepts/sansio-split.md).
