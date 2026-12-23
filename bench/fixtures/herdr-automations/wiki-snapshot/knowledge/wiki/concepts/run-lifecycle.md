---
type: concept
sources:
  - codebase-dbb3e7d
  - context
  - adr-0006-occurrences-are-dropped-not-queued
  - adr-0007-failures-are-announced
  - adr-0012-a-successful-run-may-close-its-workspace
  - adr-0014-a-gate-can-skip-a-run
updated: 2026-12-23
code_paths:
  - internal/runner
  - internal/history
  - internal/cleanup
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# Run lifecycle

States: `scheduled` → `running` → `done` | `failed` | `cancelled`. Cancelled means someone closed the run's workspace; it is not a failure. Triggers: `cron`, `catchup`, `manual`. An occurrence dropped because the previous run is still working is `skipped` (never queued, ADR 0006); `missed` means the machine slept past the catch-up window; `invalid` means the entry could not be read. Failures are announced (ADR 0007). `close_workspace: on-success` may close a done run's workspace (ADR 0012) ([source](../sources/codebase-dbb3e7d.md): `CONTEXT.md`, ADR titles). ## Details from the glossary and ADRs

- `skipped` has two reasons: the previous run of the same automation is still in flight ([source](../sources/adr-0006-occurrences-are-dropped-not-queued.md)), or a gate exited 75, `gate: nothing to do (exit 75)` ([source](../sources/adr-0014-a-gate-can-skip-a-run.md), [run-gate](run-gate.md)). The in-flight set is per automation; a run holds its slot while the gate runs.
- An occurrence never attempted is not a run: it is `missed`. `invalid` is an entry that was never runnable ([source](../sources/context.md)).
- Which statuses toast: [failure-notifications](failure-notifications.md). A gate failure is `failed`.
- `done` is recorded before `close_workspace: on-success` closes anything, because closing is also how a person cancels, and hc reads a killed terminal as cancelled. A run whose agent ended `blocked` is recorded `done` but not closed ([source](../sources/adr-0012-a-successful-run-may-close-its-workspace.md), [workspace-modes](workspace-modes.md)).
- History also holds a `read` event for the app's inbox ([source](../sources/adr-0011-the-app-backend.md)).

See [runner](../entities/runner.md), [history](../entities/history.md).
