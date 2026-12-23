---
type: source
sources: [adr-0003-model-names-not-validated]
updated: 2026-12-23
---

# Source: ADR 0003 — model names are passed through unvalidated

Raw file: `raw/docs/adr/0003-model-names-are-not-validated.md` (accepted, 2026-08-25).

- Decision: any non-empty `model` loads; it becomes `--model <value>`. Only whether the agent kind takes `--model` is validated (`config.KindAcceptsModel`).
- Why: model names move faster than any allowlist; a stale list rejects working models, which is worse than a failed run carrying the agent's own message.
- Consequences: a typo'd model shows as a failed run, not a diagnostic; `modelFlagKinds` is a known-good allowlist, not a safety gate (`herdr agent start --kind` accepts 22 kinds as of Herdr 0.8.2), so a missing kind is a false rejection.

Related: [Config](../entities/config.md), [Design decisions](../concepts/design-decisions-adrs.md)
