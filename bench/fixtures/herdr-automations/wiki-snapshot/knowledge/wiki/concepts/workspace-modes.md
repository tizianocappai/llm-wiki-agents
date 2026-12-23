---
type: concept
sources:
  - readme
  - context
  - adr-0001-cleanup-is-never-scheduled
  - adr-0009-a-run-may-share-a-workspace
  - adr-0012-a-successful-run-may-close-its-workspace
updated: 2026-12-23
---
# Workspace modes and the unread signal

`workspace:` says where a run happens: `worktree` (default; fresh worktree on branch `auto/<name>-<timestamp>`), `root` (the repo itself, sees uncommitted state), or `existing` (a fresh tab in a user-owned workspace named by `workspace_id`) ([source](../sources/readme.md)). The glossary only names `worktree` and `root` ([source](../sources/context.md); see Open contradictions).

## The unread signal

An open Herdr workspace means nobody has read the run, so the sidebar is the inbox; closing it is how you say you are done. That is why cleanup never runs on a schedule ([source](../sources/adr-0001-cleanup-is-never-scheduled.md)). Two opt-in escapes move or drop the accumulation without a reaper:

- `existing`: tabs pile up in one workspace instead of the sidebar. The plugin never creates or re-creates the workspace; a missing target fails the run. No worktree, so `cleanup` has nothing to remove, and runs sharing `repo` see each other's changes ([source](../sources/adr-0009-a-run-may-share-a-workspace.md)).
- `close_workspace: on-success`: after the run is recorded `done`, the host closes its workspace (herdr: `workspace close`; hc: `hc kill` then `hc rm`). Failed, cancelled, timed-out and blocked runs stay open; refused with `existing` ([source](../sources/adr-0012-a-successful-run-may-close-its-workspace.md)).

## Open contradictions

- `CONTEXT.md` defines workspace mode as `worktree` | `root` ([source](../sources/context.md)); the README and ADR 0009 add `existing` ([source](../sources/readme.md), [source](../sources/adr-0009-a-run-may-share-a-workspace.md)). Probably the glossary is out of date; not verified against code.
- ADR 0001 says nothing may close or reap workspaces on its own ([source](../sources/adr-0001-cleanup-is-never-scheduled.md)); ADR 0012 amends it with an opt-in close ([source](../sources/adr-0012-a-successful-run-may-close-its-workspace.md)). Treated as an amendment, not a conflict.

Related: [cleanup](../entities/cleanup.md), [run-lifecycle](run-lifecycle.md).
