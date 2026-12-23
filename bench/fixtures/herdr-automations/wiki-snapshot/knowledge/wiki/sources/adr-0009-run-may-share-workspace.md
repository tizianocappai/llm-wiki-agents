---
type: source
sources: [adr-0009-run-may-share-workspace]
updated: 2026-12-23
---

# Source: ADR 0009 — a run may share a workspace it did not create

Raw file: `raw/docs/adr/0009-a-run-may-share-a-workspace.md` (accepted, 2026-09-14).

- Decision: third mode `workspace: existing` with required `workspace_id`; each run opens a fresh tab at `repo`, without focus; several automations may share one ID. The plugin never creates the workspace; a missing or closed target fails the run.
- Why: moves accumulation (hourly chores drown the sidebar) somewhere cheaper without anything deleting anything, honouring [ADR 0001](adr-0001-cleanup-never-scheduled.md).
- Consequences: runs share `repo` and see each other's uncommitted changes; no worktree or branch, so `cleanup` has nothing to remove; board `enter` lands on the shared workspace; agent names carry the case-marked pane ID (`internal/host/host.go`); never add a "create if missing" flag.

Related: [Host](../entities/host.md), [Cleanup](../entities/cleanup.md), [Design decisions](../concepts/design-decisions-adrs.md)
