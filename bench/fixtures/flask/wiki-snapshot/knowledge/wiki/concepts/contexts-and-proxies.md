---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/ctx.py
  - src/flask/globals.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Contexts and proxies

`src/flask/globals.py` ([source](../sources/codebase-22d9247.md)) holds two `ContextVar`s, `_cv_app` (`flask.app_ctx`) and `_cv_request` (`flask.request_ctx`), and exposes Werkzeug `LocalProxy` objects over them:

- bound to the app context: `app_ctx`, `current_app`, `g`;
- bound to the request context: `request_ctx`, `request`, `session`.

Using a proxy with no active context raises the messages "Working outside of application context" or "Working outside of request context".

`src/flask/ctx.py` defines `_AppCtxGlobals` (the type of `g`), `AppContext` and `RequestContext`. `Flask.app_context()` and `Flask.request_context(environ)` create them. `RequestContext` is pushed/popped in `wsgi_app` ([Request lifecycle](request-lifecycle.md)). [inferred: pushing a request context also pushes an app context when none is active; not verified.]
