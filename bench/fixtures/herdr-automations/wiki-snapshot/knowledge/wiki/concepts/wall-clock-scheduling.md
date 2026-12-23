---
type: concept
sources:
  - codebase-dbb3e7d
  - readme
  - adr-0002-wall-clock-not-timers
updated: 2026-12-23
code_paths:
  - internal/schedule
  - internal/daemon
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# Wall-clock scheduling and catch-up

The scheduler does not arm timers: `schedule.Plan` is called every 30 s with `time.Now()` and compares it to cron occurrences (ADR 0002), so sleep and wake need no special handling. `catch_up_minutes` is how late an occurrence may still start; `-1` means only on time. There are no event triggers (ADR 0008) ([source](../sources/codebase-dbb3e7d.md)). The reason: macOS suspends the monotonic clock during sleep, so a timer armed for "in 15 hours" fires after 15 awake hours; a 9am Monday run once silently never happened. Consequences: a run resumes within one tick of wake; `schedule.State` must be persisted or a restart replays the morning; the `missed` count is answerable because every occurrence between ticks is visible ([source](../sources/adr-0002-wall-clock-not-timers.md)). `catch_up_minutes` defaults to 2 hours; older occurrences are recorded `missed` ([source](../sources/readme.md)). Event triggers are ruled out in [scope-boundaries](scope-boundaries.md).

See [schedule](../entities/schedule.md), [daemon](../entities/daemon.md).
