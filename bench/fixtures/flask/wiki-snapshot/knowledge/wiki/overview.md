---
type: overview
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask
  - pyproject.toml
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Overview

Flask 3.1.3 is a WSGI micro web framework ("A simple framework for building complex web applications", BSD-3-Clause, Python >=3.9) maintained by Pallets ([source](sources/codebase-22d9247.md)). It is a thin layer over Werkzeug (routing, request/response), Jinja2 (templates), Click (CLI), itsdangerous (signed sessions) and blinker (signals) — see [Packaging and dependencies](concepts/packaging-and-dependencies.md).

Architecture in one paragraph: `Scaffold` (shared decorators) is subclassed by the sansio `App` and `Blueprint`; `flask.Flask` extends `App` with the WSGI machinery, and `flask.Blueprint` extends the sansio one. Each request runs through `Flask.wsgi_app`, which pushes a request context and app context exposed as proxies (`request`, `session`, `current_app`, `g`).

Map:

- Core: [Flask application](entities/flask-app.md), [Scaffold and sansio layer](entities/scaffold-sansio.md), [Blueprints](entities/blueprints.md)
- Runtime: [Request lifecycle](concepts/request-lifecycle.md), [Contexts and proxies](concepts/contexts-and-proxies.md), [Signals](concepts/signals.md)
- Services: [Config](entities/config.md), [Sessions](entities/sessions.md), [JSON provider and tags](entities/json-provider-and-tags.md), [Templating](entities/templating.md), [CLI](entities/cli.md)

Not yet covered: `views.py` (View, MethodView), `helpers.py` (url_for, flash, send_file, abort, redirect), `testing.py` (FlaskClient, FlaskCliRunner), `debughelpers.py`, `logging.py`, `wrappers.py` (Request, Response), plus docs/ and examples/.

Related: [Flask application](entities/flask-app.md) · [Request lifecycle](concepts/request-lifecycle.md) · [Packaging and dependencies](concepts/packaging-and-dependencies.md)
