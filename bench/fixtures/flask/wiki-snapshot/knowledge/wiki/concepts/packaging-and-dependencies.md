---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - pyproject.toml
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Packaging and dependencies

`pyproject.toml` ([source](../sources/codebase-22d9247.md)): name `Flask`, version `3.1.3`, `requires-python >=3.9`, license BSD-3-Clause, maintainer Pallets.

Runtime dependencies: `blinker>=1.9.0`, `click>=8.1.3`, `importlib-metadata>=3.6.0` (Python < 3.10), `itsdangerous>=2.2.0`, `jinja2>=3.1.2`, `markupsafe>=2.1.1`, `werkzeug>=3.1.0`. Optional extras: `async` (`asgiref>=3.2`), `dotenv` (`python-dotenv`). Dependency groups: dev (ruff, tox, tox-uv), docs (Sphinx), tests (pytest, asgiref, greenlet, python-dotenv), typing (mypy, pyright …). Lock file: `uv.lock`. `flask.__version__` is deprecated in favour of `importlib.metadata.version("flask")`.

Related: [Overview](../overview.md) · [CLI](../entities/cli.md)
