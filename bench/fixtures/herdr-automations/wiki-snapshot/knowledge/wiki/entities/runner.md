---
type: entity
sources: [codebase-dbb3e7d, adr-0004-the-host-seam, adr-0006-occurrences-dropped-not-queued, adr-0012-successful-run-may-close-workspace, adr-0014-gate-can-skip-run, readme]
updated: 2026-12-23
code_paths: [internal/runner/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Runner (`internal/runner`)

Executes one automation end to end and is the **only writer of run history**, hence the only caller of notify ([source](../sources/codebase-dbb3e7d.md)). `Runner.Run(a, trigger)`:

1. **Overlap guard:** an in-flight map keyed by automation name; a second run of the same automation is recorded `skipped` ("previous run still in flight") and dropped, never queued (ADR 0006).
2. **Gate** (if `gate:` is set; ADR 0014): argv run in `repo` before anything is provisioned, timeout 60 s (`gateTimeout`, fixed). Exit 0 runs; exit 75 (`EX_TEMPFAIL`) records `skipped` ("gate: nothing to do (exit 75)") and returns `ErrGateSkipped`; any other exit, timeout or start failure records `failed` with the last 3 stderr lines (8 KiB buffer).
3. Records `scheduled`, calls `host.Provision`, records `running`, calls `host.Do` with `timeout_minutes`.
4. Records `done`; on error `cancelled` if `host.ErrCancelled` (workspace closed under the run), else `failed`.
5. If `close_workspace: on-success`, calls `host.Close` after recording (ADR 0012).

`New(h)` builds a silent runner (nil notifier; used by the board and `run`); `NewWith(h, n)` also toasts; `Default()` picks the host from the configured backend. `Busy()` lets the daemon decide whether it may restart. Only a `failed` status raises a toast ([TUI surfaces](tui-surfaces.md)).

## Rationale from the docs

- Gate ([ADR 0014](../sources/adr-0014-gate-can-skip-run.md)): applies to scheduled and manual runs; a broken gate fails rather than skips; while it runs the in-flight slot is held with no history entry, so a second trigger records "previous run still in flight"; on timeout only the gate's own process is killed.
- Close ([ADR 0012](../sources/adr-0012-successful-run-may-close-workspace.md)): `done` is recorded before closing, because closing is also how a person cancels; a `blocked` agent is not closed; a failed close is logged and the run stays `done`; refused at load with `workspace: existing`.
- Overlap ([ADR 0006](../sources/adr-0006-occurrences-dropped-not-queued.md)): the in-flight set is per automation. The [README](../sources/readme.md) notes the guard is per process, so the panel's `▶` can double-run.
- Seam ([ADR 0004](../sources/adr-0004-the-host-seam.md)): the runner takes a `host.Host` and is lifecycle only.

Related: [Host](host.md), [History](history.md), [Daemon](daemon.md), [Domain language](../concepts/domain-language-and-run-states.md)
