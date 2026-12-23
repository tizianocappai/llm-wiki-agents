---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/blueprints.py
  - src/flask/sansio/blueprints.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Blueprint

`Blueprint` in `src/flask/blueprints.py` (128 lines) subclasses the sansio `Blueprint(Scaffold)` in `src/flask/sansio/blueprints.py` (632 lines). The sansio module also defines `BlueprintSetupState` ([source](../sources/codebase-22d9247.md)).

A blueprint has its own `register_blueprint` (nested blueprints), and the app registers blueprints through `App.register_blueprint(blueprint, **options)` (verified by grep). [inferred: blueprints record deferred operations that are replayed through `BlueprintSetupState` at registration time.]

See [Scaffold](scaffold.md), [Flask application](flask-app.md). Example use: `examples/tutorial/flaskr/auth.py` and `blog.py` [inferred from file names].
