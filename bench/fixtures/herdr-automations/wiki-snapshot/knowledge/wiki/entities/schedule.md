---
type: entity
sources: [codebase-dbb3e7d]
updated: 2026-12-23
code_paths: [internal/schedule/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Schedule (`internal/schedule`)

A pure decision module: `Plan(cfg, State, now)` returns a `Result` of `Decision`s plus the new `State` (`LastOccurrence` per automation). Nothing here fires runs, writes history or touches files ([source](../sources/codebase-dbb3e7d.md)).

## Decision kinds

- `register` — first time seen; counting starts now, so adding an automation at noon does not fire this morning.
- `fire` — trigger `cron`, or `catchup` when more than 1 minute late.
- `missed` — skipped occurrences ("machine unavailable"), or lateness beyond the catch-up window ("catch-up disabled" when the window is 0).
- `paused` — came due while top-level `paused` is set; recorded, never replayed.

Disabled entries are skipped; automations removed from the file are dropped from state.

## Wall clock, not timers

`due()` finds the latest occurrence at or before now and counts earlier ones as skipped. It reads the wall clock because macOS suspends the monotonic clock during sleep (code comment; ADR 0002).

## Other

`NextRun` feeds the board and list; `Collision` reports automations due at the same moment within a 7-day `horizon` (it reports, never serialises). The daemon persists `State` to `schedule.json`.

Related: [Daemon](daemon.md), [Config](config.md), [Domain language](../concepts/domain-language-and-run-states.md), [Design decisions](../concepts/design-decisions-adrs.md)
