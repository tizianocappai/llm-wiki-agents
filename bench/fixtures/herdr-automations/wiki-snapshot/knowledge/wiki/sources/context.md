---
type: source
sources:
  - context
updated: 2026-12-23
---
# CONTEXT (raw/CONTEXT.md)

The project's domain language. Raw file: `raw/CONTEXT.md`. Where a term is also a Herdr term, the Herdr meaning wins.

## Content

- **Terms**: automation (never "job", "task" or "schedule"), occurrence, run (one attempt at one occurrence; an unattempted occurrence is `missed`), trigger (`cron`, `catchup`, `manual`), session (provisioned workspace plus pane; what `host.Provision` returns) vs Herdr session (a named server with its own socket; `session:` in YAML means this one), work (agent prompt or hwf delegation), diagnostic, decision (`fire`, `missed`, `register`, from `schedule.Plan`), candidate, plan, verdict (`merged`, `workspace still open`, `commits not in the default branch`).
- **Run states**: `scheduled` → `running` → `done` | `failed` | `cancelled`. `cancelled` is not a failure (closing the workspace calls a run off). `skipped` = occurrence dropped because the previous run still works. `missed` = machine asleep past the catch-up window. `invalid` = automation the scheduler could not read.
- **Easily confused**: workspace mode (`worktree` | `root`) vs Herdr's workspace; an open workspace is the durable unread signal, which is why `cleanup` never runs on a schedule; `close_workspace: on-success` says done runs need no reading (ADR 0012). `catch_up_minutes: -1` means "only on time", not "never".

Related: [readme](readme.md), [run-lifecycle](../concepts/run-lifecycle.md), [workspace-modes](../concepts/workspace-modes.md).
