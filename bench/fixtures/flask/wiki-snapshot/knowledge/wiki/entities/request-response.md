---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/wrappers.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Request and Response

`src/flask/wrappers.py` (257 lines) defines `Request(RequestBase)` and `Response(ResponseBase)`, where the bases are Werkzeug's classes (the file imports them under these aliases) ([source](../sources/codebase-22d9247.md)). `Flask.make_response` converts view return values into a `Response` (`app.py`).

The current request is reached via the `request` proxy ([Contexts and proxies](../concepts/contexts-and-proxies.md)).
