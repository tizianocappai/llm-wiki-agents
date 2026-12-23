---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/sansio
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Sansio split

`src/flask/sansio/README.md` states ([source](../sources/codebase-22d9247.md)): the folder holds code usable by alternative Flask implementations, for example Quart; it "cannot do any IO, nor be part of a likely IO path" and "cannot use the Flask globals".

Layout: `sansio/scaffold.py` (`Scaffold`), `sansio/app.py` (`App(Scaffold)`), `sansio/blueprints.py` (`Blueprint(Scaffold)`, `BlueprintSetupState`). The concrete `Flask(App)` and `Blueprint(SansioBlueprint)` sit one level up and add the WSGI and IO behaviour.

See [Scaffold](../entities/scaffold.md), [Flask application](../entities/flask-app.md), [Blueprint](../entities/blueprint.md).
