---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/sansio
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Scaffold and sansio layer

`src/flask/sansio/` holds the I/O-free base classes ([source](../sources/codebase-22d9247.md)):

- `scaffold.py` — `Scaffold`: shared registration API: `route`, `get/post/put/delete/patch`, `add_url_rule`, `endpoint`, `before_request`, `after_request`, `teardown_request`, `context_processor`, `url_value_preprocessor`, `url_defaults`, `errorhandler`, `register_error_handler`. The `setupmethod` decorator wraps setup methods. Also `find_package` for locating the package path.
- `app.py` — `App(Scaffold)`.
- `blueprints.py` — `Blueprint(Scaffold)` and `BlueprintSetupState`.

`flask.Flask` and `flask.Blueprint` extend these with the WSGI-specific behaviour.

Related: [Flask application](flask-app.md) · [Blueprints](blueprints.md)
