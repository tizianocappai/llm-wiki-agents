---
type: entity
sources: [codebase-dbb3e7d, readme, adr-0001-cleanup-never-scheduled, adr-0009-run-may-share-workspace, adr-0011-the-app-backend, adr-0012-successful-run-may-close-workspace]
updated: 2026-12-23
code_paths: [internal/cleanup/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Cleanup (`internal/cleanup`)

Removes run worktrees whose work has demonstrably landed; **never runs on a schedule** (ADR 0001), because an open workspace is the signal that nobody has read a run ([source](../sources/codebase-dbb3e7d.md)). `close_workspace: on-success` (ADR 0012) is the author's opt-out of that reading.

- Only branches with prefix `auto/` (`BranchPrefix`) are candidates.
- `Scan` returns a `Plan` (`Removable`, `Kept`); each `Candidate` has a `Verdict`: `merged` (removable: ancestor of the default branch), `workspace still open`, `commits not in the default branch` (squash-merged branches land here, the safe direction), `commits on no other branch or remote`, `uncommitted changes` (the last two come from the hc adapter).
- Two adapters: herdr (asks the Herdr server) and hc (git for worktrees, `hc ls` for "open"; dirty worktrees kept; CHANGELOG v0.15.0).
- Frontends: `cleanup` CLI (`--dry-run`, `--yes`) and the board's `c` key.

## Rationale from the docs

- Default is keep; `Plan` reports counts so accumulation stays visible; nothing here may ever be wired into the daemon's tick ([ADR 0001](../sources/adr-0001-cleanup-never-scheduled.md)).
- Runs with `workspace: existing` leave no worktree or branch, so cleanup has nothing for them ([ADR 0009](../sources/adr-0009-run-may-share-workspace.md)); their tabs accumulate and nothing reaps them ([README](../sources/readme.md)).
- `close_workspace: on-success` closes the workspace but leaves the worktree on disk for cleanup ([ADR 0012](../sources/adr-0012-successful-run-may-close-workspace.md)).
- Removal: the worktree is never removed by force; the branch goes with `git branch -d` under herdr, and under hc after a check of every other branch and remote, then `-D`. If `hc` cannot answer, cleanup fails and removes nothing ([README](../sources/readme.md), [ADR 0011](../sources/adr-0011-the-app-backend.md)).

Related: [Host](host.md), [TUI surfaces](tui-surfaces.md), [Design decisions](../concepts/design-decisions-adrs.md)
