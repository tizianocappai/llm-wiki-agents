---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-22
code_paths:
  - src/flask/templating.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Templating

`src/flask/templating.py` (220 lines) ([source](../sources/codebase-22d9247.md)) defines the Jinja `Environment` subclass, `DispatchingJinjaLoader(BaseLoader)`, and the functions `render_template` and `render_template_string`. The signals `before_render_template` and `template_rendered` are defined in `signals.py`. [inferred: the dispatching loader looks templates up across the app and its blueprints.]
