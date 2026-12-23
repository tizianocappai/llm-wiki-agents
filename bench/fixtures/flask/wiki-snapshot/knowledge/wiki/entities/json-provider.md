---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/json/__init__.py
  - src/flask/json/provider.py
  - src/flask/json/tag.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# JSON provider

`src/flask/json/` ([source](../sources/codebase-22d9247.md)):

- `provider.py`: `JSONProvider` (base) and `DefaultJSONProvider`.
- `tag.py`: `TaggedJSONSerializer` with tag classes `TagDict`, `PassDict`, `TagTuple`, `PassList`, `TagBytes`, `TagMarkup`, `TagUUID`, `TagDateTime`, all deriving from `JSONTag`.
- `__init__.py`: module-level JSON helpers [inferred].

[inferred: the tagged serializer round-trips non-JSON types and is used for session cookie contents; see [Sessions](sessions.md). Not verified in the body of `sessions.py`.]
