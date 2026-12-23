---
type: source
sources: [adr-0002-wall-clock-not-timers]
updated: 2026-12-23
---

# Source: ADR 0002 — the scheduler reads the wall clock

Raw file: `raw/docs/adr/0002-wall-clock-not-timers.md` (accepted, 2026-08-25, decision made in b94280e).

- Decision: `schedule.Plan` is called every 30 s with `time.Now()` and compared with the last recorded occurrence; no timers are armed.
- Why: macOS suspends the monotonic clock during sleep, so a timer for "in 15 hours" fires after 15 awake hours; a 9am Monday run silently never happened. Wall-clock arithmetic notices on wake and makes catch-up expressible.
- Consequences: a run resumes within one tick of waking; `schedule.State` must be persisted or a restart replays the morning; the `missed` count is answerable.

Related: [Schedule](../entities/schedule.md), [Daemon](../entities/daemon.md), [Design decisions](../concepts/design-decisions-adrs.md)
