---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/app.py
  - src/flask/sansio/app.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Flask application

`flask.Flask` (`src/flask/app.py`, class at line 81) subclasses the sansio `App` (`src/flask/sansio/app.py`), which subclasses `Scaffold` ([Scaffold and sansio layer](scaffold-sansio.md)). Flask adds the WSGI parts: `__call__` delegates to `wsgi_app`, so middleware can wrap `app.wsgi_app` without losing the app object ([source](../sources/codebase-22d9247.md)).

Key methods in `app.py`: `run`, `wsgi_app`, `full_dispatch_request`, `dispatch_request`, `finalize_request`, `handle_user_exception`, `handle_exception`, `make_response`, `preprocess_request`, `process_response`, `do_teardown_request`, `do_teardown_appcontext`, `app_context`, `request_context`, `ensure_sync` (wraps sync view functions for async support).

Class attributes `request_class = Request` and `response_class = Response` (from `wrappers.py`) are the hooks for subclassing. `default_config` is an `ImmutableDict` of defaults, documented in [Config](config.md).

Related: [Request lifecycle](../concepts/request-lifecycle.md) · [Config](config.md) · [Blueprints](blueprints.md) · [Contexts and proxies](../concepts/contexts-and-proxies.md)
