---
type: source
sources:
  - adr-0006-occurrences-are-dropped-not-queued
updated: 2026-12-23
---
# ADR 0006 — overlapping occurrences are dropped, never queued

Raw: `raw/docs/adr/0006-occurrences-are-dropped-not-queued.md`. Accepted, 2026-08-25.

- Decision: an occurrence that comes due while the same automation's previous run is still working is dropped and recorded `skipped`. No queue. The in-flight set is per automation, so a long nightly job never blocks morning triage.
- Automations due in the same minute all start; nothing serialises across automations. `list` and the wizard report overlaps while the cron is still changeable.
- Why: queueing unattended runs means an overnight backlog starting at once on wake; Herdr honours the cron literally and a queue would silently disagree. Dropping is acceptable only because `skipped` is recorded.
- Consequences: an automation slower than its period runs less often than its cron says; `runner.Busy()` is what the daemon checks before re-execing on upgrade.
