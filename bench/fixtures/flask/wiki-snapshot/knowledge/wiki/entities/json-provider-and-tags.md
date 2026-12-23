---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/json
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# JSON provider and tags

`src/flask/json/` ([source](../sources/codebase-22d9247.md)):

- `__init__.py` — `dumps`, `dump`, `loads`, `load`, `jsonify`.
- `provider.py` — `JSONProvider` (base) and `DefaultJSONProvider`, with defaults `ensure_ascii = True`, `sort_keys = True`, `compact = None` (None means compact unless in debug mode).
- `tag.py` — `TaggedJSONSerializer` and tag classes `TagDict`, `PassDict`, `TagTuple`, `PassList`, `TagBytes`, `TagMarkup`, `TagUUID`, `TagDateTime`, used for the session cookie.

Related: [Sessions](sessions.md) · [Flask application](flask-app.md)
