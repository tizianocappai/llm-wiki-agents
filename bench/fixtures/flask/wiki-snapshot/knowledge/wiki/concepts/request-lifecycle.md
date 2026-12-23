---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/app.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Request lifecycle

Read from `src/flask/app.py` ([source](../sources/codebase-22d9247.md)):

1. `wsgi_app(environ, start_response)` builds `ctx = self.request_context(environ)` and calls `ctx.push()`.
2. `full_dispatch_request()` sends `request_started`, runs `preprocess_request()`; if that returns no response, `dispatch_request()` looks up `request.url_rule` and calls `view_functions[rule.endpoint]` through `ensure_sync` with the view args. Routing exceptions are raised there.
3. `finalize_request` → `make_response`, `process_response`, then `request_finished`.
4. Unhandled exceptions go to `handle_exception`.
5. In `finally`, `ctx.pop(error)` runs teardown even on errors (the error is dropped if `should_ignore_error`). With the Werkzeug debugger the contexts are preserved via `werkzeug.debug.preserve_context`.

Related: [Flask application](../entities/flask-app.md) · [Contexts and proxies](contexts-and-proxies.md) · [Signals](signals.md)
