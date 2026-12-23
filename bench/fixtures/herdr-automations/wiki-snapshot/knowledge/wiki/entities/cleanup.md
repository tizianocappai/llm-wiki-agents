---
type: entity
sources:
  - codebase-dbb3e7d
  - readme
  - context
  - adr-0001-cleanup-is-never-scheduled
  - adr-0011-the-app-backend
  - adr-0012-a-successful-run-may-close-its-workspace
updated: 2026-12-23
code_paths:
  - internal/cleanup
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# cleanup

Removes run worktrees whose work has demonstrably landed. It is never scheduled (ADR 0001): an open workspace is the signal that a run is unread, so the default is to keep. It builds Candidates with a Verdict (merged / workspace still open / commits not in the default branch) ([source](../sources/codebase-dbb3e7d.md): package comment, `CONTEXT.md`). `hc.go` is the herdr-core variant [inferred from name]. CLI: `cleanup --dry-run`, `--yes`.

Documented rules:

- Triggered only by `herdr-automations cleanup` or `c` on the board; `Plan` reports counts so accumulation stays visible; nothing may be wired into the daemon tick ([source](../sources/adr-0001-cleanup-is-never-scheduled.md)).
- Removes only worktrees whose branch is an ancestor of the default branch (merged, or the agent made no commit); anything with an open workspace or unique commits is kept and the reason printed. It asks once, never forces removal (git refuses a dirty checkout), and deletes the branch only when its commits are held elsewhere (`git branch -d` under herdr; under hc a check of all other branches and remotes, then `-D`) ([source](../sources/readme.md)).
- Under hc it reads `git worktree list` and treats a worktree as open when a live `hc` terminal has its folder inside; dirty worktrees are kept; a branch's own pushed copy does not count as landed; if `hc` cannot answer it fails and removes nothing ([source](../sources/adr-0011-the-app-backend.md), [source](../sources/readme.md)).
- `existing`-mode runs leave nothing for it to remove ([workspace-modes](../concepts/workspace-modes.md)). `close_workspace: on-success` closes the workspace but leaves the worktree for cleanup ([source](../sources/adr-0012-a-successful-run-may-close-its-workspace.md)).
