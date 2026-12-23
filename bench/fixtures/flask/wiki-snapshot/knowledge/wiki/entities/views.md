---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/views.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Views

`src/flask/views.py` (191 lines) ([source](../sources/codebase-22d9247.md)) defines `View`, with a `dispatch_request(self)` method, and `MethodView(View)`, whose `dispatch_request(self, **kwargs)` is verified by grep. [inferred: `MethodView` dispatches to methods named after HTTP verbs; `View` offers an `as_view` factory.]
