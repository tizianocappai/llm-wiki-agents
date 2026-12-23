---
type: source
sources: [adr-0001-cleanup-never-scheduled]
updated: 2026-12-23
---

# Source: ADR 0001 — cleanup is never scheduled

Raw file: `raw/docs/adr/0001-cleanup-is-never-scheduled.md` (accepted, 2026-08-25).

- Decision: nothing in `internal/cleanup` runs on a schedule; removal is explicit (`herdr-automations cleanup`, or `c` on the board); default is keep.
- Why: an open workspace is the only durable signal of an unread run; Herdr's sidebar is the inbox. A reaper would delete that signal. `Plan` still reports counts.
- Consequence: worktrees pile up on purpose; nothing here may ever be wired into the daemon's tick.
- Amended by [ADR 0012](adr-0012-successful-run-may-close-workspace.md) (opt-in close on success).

Related: [Cleanup](../entities/cleanup.md), [Design decisions](../concepts/design-decisions-adrs.md)
