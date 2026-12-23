---
type: entity
sources:
  - codebase-dbb3e7d
  - adr-0004-the-host-seam
  - adr-0006-occurrences-are-dropped-not-queued
  - adr-0007-failures-are-announced
  - adr-0012-a-successful-run-may-close-its-workspace
  - adr-0014-a-gate-can-skip-a-run
updated: 2026-12-23
code_paths:
  - internal/runner
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# runner

Executes one automation end to end (`Runner.Run(automation, trigger)`) and records each state transition in [history](history.md). It handles the lifecycle: skip an overlapping run, run the gate (`runGate`), record the outcome, and decide whether a failure was a failure at all (`statusFor`) ([source](../sources/codebase-dbb3e7d.md)). Provisioning and talking to the agent are delegated to the [host](host.md) seam; notification to `internal/notify`.

Documented rules:

- Lifecycle only: it takes a `host.Host`, so `Run` is testable end to end against a fake ([source](../sources/adr-0004-the-host-seam.md)).
- The in-flight set is per automation; an overlapping occurrence is `skipped`, never queued; `Busy()` is checked before the daemon re-execs ([source](../sources/adr-0006-occurrences-are-dropped-not-queued.md)).
- `record` is the only writer of history and the only caller of `notify`; the board and CLI `run` use a nil notifier ([source](../sources/adr-0007-failures-are-announced.md)).
- Gate runs before provisioning ([run-gate](../concepts/run-gate.md)).
- With `close_workspace: on-success` it records `done` first, then asks the host to close; a failed close is logged ([source](../sources/adr-0012-a-successful-run-may-close-its-workspace.md)).

See [run lifecycle](../concepts/run-lifecycle.md).
