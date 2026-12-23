---
type: overview
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask
  - pyproject.toml
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Overview

Flask 3.1.3 is a lightweight WSGI web application framework from Pallets, built on Werkzeug and Jinja. Its README says it "doesn't enforce any dependencies or project layout" ([source](sources/codebase-22d9247.md)).

## Map of the package (`src/flask/`)

| Area | Page |
|---|---|
| Application object, WSGI entry | [Flask application](entities/flask-app.md) |
| Shared base of app and blueprint | [Scaffold](entities/scaffold.md) |
| Modular route groups | [Blueprint](entities/blueprint.md) |
| `flask` command | [CLI](entities/flask-cli.md) |
| Configuration | [Config](entities/config.md) |
| Cookie sessions | [Sessions](entities/sessions.md) |
| JSON | [JSON provider](entities/json-provider.md) |
| Request/Response classes | [Request and Response](entities/request-response.md) |
| Jinja integration | [Templating](entities/templating.md) |
| Class-based views | [Views](entities/views.md) |
| Test client and CLI runner | [Testing utilities](entities/testing-utilities.md) |

Cross-cutting concepts: [Request lifecycle](concepts/request-lifecycle.md), [Contexts and proxies](concepts/contexts-and-proxies.md), [Sansio split](concepts/sansio-split.md).

## Repository facts

- Python >=3.9; runtime dependencies: blinker, click, itsdangerous, jinja2, markupsafe, werkzeug ([source](sources/codebase-22d9247.md)).
- Entry points: the `flask` console script (`flask.cli:main`) and the WSGI callable `Flask.__call__` ([source](sources/codebase-22d9247.md)).
- Signals (blinker) are defined in `src/flask/signals.py`: template_rendered, before_render_template, request_started, request_finished, request_tearing_down, got_request_exception, appcontext_tearing_down, appcontext_pushed, appcontext_popped, message_flashed ([source](sources/codebase-22d9247.md)).
- Surrounding material: Sphinx docs in `docs/`, example apps in `examples/` (tutorial, javascript, celery), pytest suite in `tests/`, CI in `.github/workflows/`. No ADRs exist.

## Not yet covered

`helpers.py` (url_for, redirect, abort, flash, send_file, ...), `logging.py`, `debughelpers.py`, `typing.py`, docs content, tests, examples, CI.
