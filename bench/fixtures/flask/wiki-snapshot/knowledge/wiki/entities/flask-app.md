---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/app.py
  - src/flask/sansio/app.py
  - src/flask/__init__.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Flask application

`class Flask(App)` in `src/flask/app.py` (about 1,500 lines) is the central object and the WSGI application. It extends the IO-free `App` in `src/flask/sansio/app.py`, which extends [Scaffold](scaffold.md) ([source](../sources/codebase-22d9247.md)).

Methods present in `app.py` (verified by grep): `run`, `test_client`, `test_cli_runner`, `handle_user_exception`, `handle_exception`, `dispatch_request`, `full_dispatch_request`, `make_response`, `preprocess_request`, `process_response`, `app_context`, `request_context`, `wsgi_app`, `__call__`. `register_blueprint` lives in `sansio/app.py`.

`__call__` delegates to `wsgi_app`, so middleware can be applied as `app.wsgi_app = MyMiddleware(app.wsgi_app)` (from the `wsgi_app` docstring). See [Request lifecycle](../concepts/request-lifecycle.md).

Related: [Blueprint](blueprint.md), [Config](config.md), [Sessions](sessions.md), [Templating](templating.md), [Sansio split](../concepts/sansio-split.md).
