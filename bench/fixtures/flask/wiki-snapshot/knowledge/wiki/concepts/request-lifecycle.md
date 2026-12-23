---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/app.py
  - src/flask/signals.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Request lifecycle

`Flask.wsgi_app(environ, start_response)` in `src/flask/app.py` ([source](../sources/codebase-22d9247.md)):

1. `ctx = self.request_context(environ)`.
2. `ctx.push()`, then `response = self.full_dispatch_request()`.
3. On `Exception`, `response = self.handle_exception(e)`; on other `BaseException`, the error is recorded and re-raised.
4. `return response(environ, start_response)`.
5. In `finally`: if `werkzeug.debug.preserve_context` is in `environ`, the current app and request contexts are handed to it; if `should_ignore_error(error)`, the error is cleared; then `ctx.pop(error)`.

Per the docstring, teardown functions run even when an unhandled error occurs. `full_dispatch_request` (line 904) is built on `preprocess_request`, `dispatch_request`, `handle_user_exception`, `make_response` and `process_response` [inferred from the method names; the body was not read].

Lifecycle signals are in `signals.py`: request_started, request_finished, request_tearing_down, got_request_exception, plus the appcontext signals.

See [Contexts and proxies](contexts-and-proxies.md), [Flask application](../entities/flask-app.md).
