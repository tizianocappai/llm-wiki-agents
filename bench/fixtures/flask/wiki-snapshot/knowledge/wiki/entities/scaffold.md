---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/sansio/scaffold.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Scaffold

`class Scaffold` in `src/flask/sansio/scaffold.py` (about 790 lines) is the base class of both the sansio `App` and the sansio `Blueprint` ([source](../sources/codebase-22d9247.md)). It defines `register_error_handler` (verified). [inferred: it also holds the shared decorators for routes, hooks and error handlers, since app and blueprint expose the same API; the body was not read.]

See [Flask application](flask-app.md), [Blueprint](blueprint.md), [Sansio split](../concepts/sansio-split.md).
