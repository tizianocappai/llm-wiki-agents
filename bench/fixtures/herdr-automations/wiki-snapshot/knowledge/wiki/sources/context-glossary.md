---
type: source
sources: [context-glossary]
updated: 2026-12-23
---

# Source: CONTEXT.md

Raw file: `raw/CONTEXT.md` — the project's domain language. Where a term is also a Herdr term, Herdr's meaning wins.

## Takeaways

- Terms: automation (never "job"/"task"), occurrence, run, trigger (`cron`, `catchup`, `manual`), session (provisioned workspace + pane, from `host.Provision`) vs Herdr session, work (agent prompt or hwf delegation), diagnostic, decision (`fire`/`missed`/`register`), candidate, plan, verdict.
- Run states: `scheduled` → `running` → `done` | `failed` | `cancelled`; `skipped` = dropped because the previous run was still working; `missed` = never attempted; `invalid` = entry the scheduler could not read.
- `cancelled` is not a failure: closing a run's workspace is how one is called off.
- Workspace mode vs Herdr workspace; `catch_up_minutes: -1` means "only on time", not "never".
- Glossary says workspace mode is `worktree` | `root`, while the README and [ADR 0009](adr-0009-run-may-share-workspace.md) add `existing`; see the contradiction note in [Domain language](../concepts/domain-language-and-run-states.md).
- Glossary defines `skipped` only as overlap; [ADR 0014](adr-0014-gate-can-skip-run.md) also records gate skips as `skipped`.

Related: [Domain language](../concepts/domain-language-and-run-states.md), [Runner](../entities/runner.md), [History](../entities/history.md)
