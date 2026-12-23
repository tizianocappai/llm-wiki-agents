---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/ctx.py
  - src/flask/globals.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Contexts and proxies

`src/flask/ctx.py` defines `AppContext`, `RequestContext`, `_AppCtxGlobals` (the `g` object), `after_this_request`, `copy_current_request_context`, `has_request_context`, `has_app_context`. `src/flask/globals.py` stores them in `ContextVar`s (`_cv_app`, `_cv_request`) and exposes Werkzeug `LocalProxy` objects: `app_ctx`, `current_app`, `g` (app context) and `request_ctx`, `request`, `session` (request context). Outside a context they raise "Working outside of application context." / "Working outside of request context." ([source](../sources/codebase-22d9247.md)).

Related: [Request lifecycle](request-lifecycle.md) · [Sessions](../entities/sessions.md) · [Flask application](../entities/flask-app.md)
