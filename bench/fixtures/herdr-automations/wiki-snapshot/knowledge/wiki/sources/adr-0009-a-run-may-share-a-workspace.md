---
type: source
sources:
  - adr-0009-a-run-may-share-a-workspace
updated: 2026-12-23
---
# ADR 0009 — a run may share a workspace it did not create

Raw: `raw/docs/adr/0009-a-run-may-share-a-workspace.md`. Accepted, 2026-09-14.

- Context: each run opens a workspace; for hourly chores that is 24 a day and drowns the unread signal of ADR 0001. Reaping on a timer is forbidden by ADR 0001.
- Decision: third mode `workspace: existing` with a required `workspace_id`. Each run opens a fresh tab in that workspace at `repo`, without focus; several automations may share the ID. The plugin never creates the workspace; a missing or closed target fails the run.
- Why: moves accumulation somewhere cheaper without deleting anything; the file alone decides where a run lands.
- Consequences: runs share `repo` as working directory and see each other's changes (like `root`); no worktree or branch, so `cleanup` has nothing to remove; `enter` lands on the shared workspace (the run's pane ID is in history); agent names must carry the case-marked pane ID (`internal/host/host.go`). Never add a "create if missing" flag.
