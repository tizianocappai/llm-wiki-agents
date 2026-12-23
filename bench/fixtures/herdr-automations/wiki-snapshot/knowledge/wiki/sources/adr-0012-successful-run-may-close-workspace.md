---
type: source
sources: [adr-0012-successful-run-may-close-workspace]
updated: 2026-12-23
---

# Source: ADR 0012 — a successful run may close its workspace

Raw file: `raw/docs/adr/0012-a-successful-run-may-close-its-workspace.md` (accepted, 2026-11-04; amends [ADR 0001](adr-0001-cleanup-never-scheduled.md); issue #13).

- Decision: opt-in `close_workspace: never | on-success`, default `never`. The runner records `done` first, then asks the host to close: TUI `herdr workspace close <id>` (worktree and uncommitted files stay); hc `hc kill` then `hc rm` (the app removes the space).
- A run whose agent ended `blocked` is not closed (Herdr's `agent wait` treats blocked as settled, so it is recorded `done`). `on-success` with `workspace: existing` is refused at load.
- Why record before close: closing is also how a person cancels, and the hc host reads a killed terminal as cancelled.
- Rejected: `on-finish`, timer reaping or `cleanup` closing workspaces, closing by default.
- Consequences: a closed run is reachable only through `history` and its worktree; a failed close is logged, the run stays `done`.

Related: [Cleanup](../entities/cleanup.md), [Runner](../entities/runner.md), [Config](../entities/config.md)
