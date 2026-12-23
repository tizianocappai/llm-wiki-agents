---
type: concept
sources: [codebase-22d9247]
updated: 2026-12-23
code_paths:
  - src/flask/signals.py
verified_at: 22d924701a6ae2e4cd01e9a15bbaf3946094af65
---

# Signals

`src/flask/signals.py` creates a blinker `Namespace` with ten signals ([source](../sources/codebase-22d9247.md)): `template_rendered`, `before_render_template`, `request_started`, `request_finished`, `request_tearing_down`, `got_request_exception`, `appcontext_tearing_down`, `appcontext_pushed`, `appcontext_popped`, `message_flashed`. `app.py` sends `request_started` and `request_finished` with `_async_wrapper=self.ensure_sync`.

Related: [Request lifecycle](request-lifecycle.md) · [Templating](../entities/templating.md) · [Contexts and proxies](contexts-and-proxies.md)
