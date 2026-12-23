---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/blueprints.py
  - src/flask/sansio/blueprints.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Blueprints

`Blueprint` (`src/flask/sansio/blueprints.py`, line 119) records routes and handlers to be applied to an app later. Its constructor takes `url_prefix` among other options. `register_blueprint(blueprint, **options)` registers a blueprint. `BlueprintSetupState` joins `url_prefix` and rule with `"/".join(...)` when adding rules, and a `url_prefix` option passed at registration overrides the blueprint's own. `src/flask/blueprints.py` (128 lines) is the thin `Blueprint(SansioBlueprint)` subclass ([source](../sources/codebase-22d9247.md)).

Related: [Scaffold and sansio layer](scaffold-sansio.md) · [Flask application](flask-app.md) · [Templating](templating.md)
