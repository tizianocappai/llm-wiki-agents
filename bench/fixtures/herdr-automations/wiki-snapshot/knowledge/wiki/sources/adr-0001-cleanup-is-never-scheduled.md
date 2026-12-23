---
type: source
sources:
  - adr-0001-cleanup-is-never-scheduled
updated: 2026-12-23
---
# ADR 0001 — cleanup is never scheduled

Raw: `raw/docs/adr/0001-cleanup-is-never-scheduled.md`. Accepted, 2026-08-25.

- Runs leave worktrees behind; the obvious fix, reaping on a timer, is rejected.
- Decision: nothing in `internal/cleanup` runs on a schedule. Removal is an explicit act (`herdr-automations cleanup`, or `c` on the board); default is keep.
- Why: an open workspace is a run nobody has read, so Herdr's sidebar is the inbox for unattended work; a reaper would delete that signal. `Plan` reports counts so accumulation stays visible.
- Consequences: worktrees pile up for owners who never clean up (accepted); nothing may be wired into the daemon's tick.
- Amended by [ADR 0012](adr-0012-a-successful-run-may-close-its-workspace.md).
