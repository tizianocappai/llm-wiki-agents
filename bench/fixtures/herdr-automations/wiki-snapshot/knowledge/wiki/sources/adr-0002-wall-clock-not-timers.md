---
type: source
sources:
  - adr-0002-wall-clock-not-timers
updated: 2026-12-23
---
# ADR 0002 — the scheduler reads the wall clock

Raw: `raw/docs/adr/0002-wall-clock-not-timers.md`. Accepted, 2026-08-25 (decision made in commit b94280e).

- Decision: `schedule.Plan` is called every 30 seconds with `time.Now()` and compares against the last occurrence recorded; no timers are armed for future occurrences.
- Why: macOS suspends the monotonic clock during sleep, so a timer for "in 15 hours" fires after 15 awake hours (a 9am Monday run silently never happened). Wall-clock arithmetic notices the occurrence on wake and makes catch-up expressible.
- Consequences: a run resumes within one tick of wake; `schedule.State` must be persisted or a restart replays the morning; every occurrence between ticks is visible, so the `missed` count is answerable.
