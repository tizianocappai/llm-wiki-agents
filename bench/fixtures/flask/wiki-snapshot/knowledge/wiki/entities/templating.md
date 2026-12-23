---
type: entity
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/templating.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Templating

`src/flask/templating.py` ([source](../sources/codebase-22d9247.md)): `Environment` (Jinja environment aware of the app and blueprint-prefixed names), `DispatchingJinjaLoader`, `render_template`, `render_template_string`, `stream_template`, `stream_template_string`, and `_default_template_ctx_processor`. Rendering emits `before_render_template` and `template_rendered` ([Signals](../concepts/signals.md)); `EXPLAIN_TEMPLATE_LOADING` and `TEMPLATES_AUTO_RELOAD` are config keys ([Config](config.md)).

Related: [Signals](../concepts/signals.md) · [Blueprints](blueprints.md) · [Config](config.md)
