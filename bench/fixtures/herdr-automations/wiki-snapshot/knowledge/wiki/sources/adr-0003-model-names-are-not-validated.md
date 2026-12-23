---
type: source
sources:
  - adr-0003-model-names-are-not-validated
updated: 2026-12-23
---
# ADR 0003 — model names are passed through unvalidated

Raw: `raw/docs/adr/0003-model-names-are-not-validated.md`. Accepted, 2026-08-25.

- `model:` becomes `--model <value>` on the agent. Any non-empty value loads.
- What is validated: whether the agent kind takes `--model` at all (`config.KindAcceptsModel`), since Herdr forwards the flag verbatim and a kind without it fails to start.
- Why: model names move faster than any list; a stale allowlist rejects working models, which is worse than the agent refusing a bad one (the run is recorded `failed` with the agent's message).
- Consequences: a typo'd model is a failed run, not a diagnostic; `modelFlagKinds` needs updating for new kinds; it is a known-good allowlist, not a safety gate (Herdr 0.8.2 accepts 22 kinds, more than the table lists), so a missing kind is a false rejection.
