---
type: source
sources: [adr-0006-occurrences-dropped-not-queued]
updated: 2026-12-23
---

# Source: ADR 0006 — overlapping occurrences are dropped, never queued

Raw file: `raw/docs/adr/0006-occurrences-are-dropped-not-queued.md` (accepted, 2026-08-25).

- Decision: an occurrence arriving while the same automation is still running is dropped and recorded `skipped`. The in-flight set is per automation; automations due at the same minute all start. `list` and the wizard report overlaps.
- Why: queueing unattended runs yields an overnight backlog starting at once on wake; Herdr honours the cron literally. Dropping is acceptable only because it is recorded.
- Consequences: an automation slower than its period runs less often, and history shows why; the daemon checks `runner.Busy()` before re-execing on upgrade.

Related: [Runner](../entities/runner.md), [History](../entities/history.md), [Design decisions](../concepts/design-decisions-adrs.md)
