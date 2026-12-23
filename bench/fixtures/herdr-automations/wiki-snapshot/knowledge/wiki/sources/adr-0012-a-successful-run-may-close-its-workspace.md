---
type: source
sources:
  - adr-0012-a-successful-run-may-close-its-workspace
updated: 2026-12-23
---
# ADR 0012 — a successful run may close its workspace

Raw: `raw/docs/adr/0012-a-successful-run-may-close-its-workspace.md`. Accepted, 2026-11-04; amends [ADR 0001](adr-0001-cleanup-is-never-scheduled.md).

- Context: for weekend-checked or hourly chores the open-workspace signal is noise; unread runs even made the next run fail (#13). Users told the agent to run `herdr workspace close $HERDR_WORKSPACE_ID`.
- Decision: opt-in `close_workspace: never | on-success` (default `never`). With `on-success` the runner records `done`, then asks the host to close: TUI `herdr workspace close <id>` (worktree and uncommitted files stay, measured 2026-11-04); hc `hc kill` then `hc rm` (the app removes the space itself, measured 2026-11-04).
- A run whose agent ended `blocked` is not closed (Herdr's `agent wait` counts blocked as settled, so it is recorded `done` while waiting on a person). `on-success` with `workspace: existing` is refused at load (closing a tab can close the shared workspace).
- Why: the automation's author knows whether runs need reading; `done` is recorded before closing because the hc host reads a killed terminal as cancelled.
- Rejected: `on-finish` (closing failures), timer reaping or `cleanup` closing workspaces, closing by default.
- Consequences: a closed run is reachable only through `history` and its worktree; a failed close is logged, the run stays `done`.
