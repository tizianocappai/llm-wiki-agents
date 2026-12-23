---
type: concept
sources: [codebase-dbb3e7d, adr-0001-cleanup-never-scheduled, adr-0002-wall-clock-not-timers, adr-0003-model-names-not-validated, adr-0004-the-host-seam, adr-0005-partial-config-load, adr-0006-occurrences-dropped-not-queued, adr-0007-failures-are-announced, adr-0008-no-event-triggers, adr-0009-run-may-share-workspace, adr-0010-daemon-belongs-to-no-session, adr-0011-the-app-backend, adr-0012-successful-run-may-close-workspace, adr-0013-windows-community-hc-only, adr-0014-gate-can-skip-run, adr-0015-env-for-hc]
updated: 2026-12-23
code_paths: [docs/adr/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Design decisions (ADRs 0001–0015)

All accepted ([source](../sources/codebase-dbb3e7d.md)); files in `docs/adr/`. Titles, status and dates were read from the files; bodies only for 0004 and 0011.

| ADR | Title | Date |
|---|---|---|
| 0001 | cleanup is never scheduled | 2026-08-25 |
| 0002 | the scheduler reads the wall clock | 2026-08-25 |
| 0003 | model names are passed through unvalidated | 2026-08-25 |
| 0004 | driving Herdr sits behind a two-method seam | 2026-08-25 |
| 0005 | a bad entry costs one automation, not all of them | 2026-08-25 |
| 0006 | overlapping occurrences are dropped, never queued | 2026-08-25 |
| 0007 | a failure raises a Herdr toast | 2026-09-01 |
| 0008 | no event triggers | 2026-09-01 |
| 0009 | a run may share a workspace it did not create | 2026-09-14 |
| 0010 | the daemon belongs to no Herdr session | 2026-10-19 |
| 0011 | the Herdr app is a second host, and the panel only talks to the CLI | 2026-10-30 |
| 0012 | a successful run may close its workspace (amends 0001) | 2026-11-04 |
| 0013 | Windows is community-supported and hc-only | 2026-11-04 |
| 0014 | a gate can skip a run | 2026-11-21 |
| 0015 | a per-automation `env:` through env(1) | 2026-12-09 |

Where each shows up: 0001/0012 [cleanup](../entities/cleanup.md); 0002 [schedule](../entities/schedule.md); 0004 [host](../entities/host.md); 0005 [config](../entities/config.md); 0006/0014 [runner](../entities/runner.md); 0007 [TUI surfaces](../entities/tui-surfaces.md); 0009 `existing` workspace mode ([host](../entities/host.md)); 0010 [daemon](../entities/daemon.md); 0011/0013/0015 [backends](backends-herdr-and-hc.md). All 15 ADR bodies are now ingested, one source page each ([0001](../sources/adr-0001-cleanup-never-scheduled.md), [0002](../sources/adr-0002-wall-clock-not-timers.md), [0003](../sources/adr-0003-model-names-not-validated.md), [0004](../sources/adr-0004-the-host-seam.md), [0005](../sources/adr-0005-partial-config-load.md), [0006](../sources/adr-0006-occurrences-dropped-not-queued.md), [0007](../sources/adr-0007-failures-are-announced.md), [0008](../sources/adr-0008-no-event-triggers.md), [0009](../sources/adr-0009-run-may-share-workspace.md), [0010](../sources/adr-0010-daemon-belongs-to-no-session.md), [0011](../sources/adr-0011-the-app-backend.md), [0012](../sources/adr-0012-successful-run-may-close-workspace.md), [0013](../sources/adr-0013-windows-community-hc-only.md), [0014](../sources/adr-0014-gate-can-skip-run.md), [0015](../sources/adr-0015-env-for-hc.md)).

## Key reasoning

- **The open workspace is the inbox** (0001): cleanup is never scheduled; 0009 (shared workspace) and 0012 (`close_workspace: on-success`) relieve volume without a reaper ([0001](../sources/adr-0001-cleanup-never-scheduled.md), [0009](../sources/adr-0009-run-may-share-workspace.md), [0012](../sources/adr-0012-successful-run-may-close-workspace.md)).
- **Nothing silent**: partial config load with Diagnostics (0005), `skipped` recorded for dropped occurrences (0006), toast policy by status (0007: `failed` immediate; `missed`/`invalid` grouped per tick; no toast for `cancelled`, `skipped`, `done`) ([0005](../sources/adr-0005-partial-config-load.md), [0006](../sources/adr-0006-occurrences-dropped-not-queued.md), [0007](../sources/adr-0007-failures-are-announced.md)).
- **Wall clock, not timers** (0002) because macOS suspends the monotonic clock in sleep ([source](../sources/adr-0002-wall-clock-not-timers.md)).
- **Seams**: `host.Host` with `Provision`/`Do` (0004), reused for hc (0011); the app panel talks only to the CLI ([0004](../sources/adr-0004-the-host-seam.md), [0011](../sources/adr-0011-the-app-backend.md)).
- **Scope limits**: no event triggers (0008), no queue, no model allowlist (0003), Windows hc-only (0013) ([0008](../sources/adr-0008-no-event-triggers.md), [0003](../sources/adr-0003-model-names-not-validated.md), [0013](../sources/adr-0013-windows-community-hc-only.md)).
- **Later additions**: `gate:` (0014, exit 75 = skip) and hc-only `env:` (0015) ([0014](../sources/adr-0014-gate-can-skip-run.md), [0015](../sources/adr-0015-env-for-hc.md)).

## Open contradictions

- **`env:` per automation.** [ADR 0008](../sources/adr-0008-no-event-triggers.md) (2026-09-01) lists `env:` as "out of scope, upstream issue" because `--env` is not on `worktree create`. [ADR 0015](../sources/adr-0015-env-for-hc.md) (2026-12-09) adds `env:`, but only under `backend: hc`. Likely a later decision narrowing the earlier one (not marked as superseding in either ADR); left open.
- **ADR 0001 vs 0012.** 0012 states it amends 0001 ([source](../sources/adr-0012-successful-run-may-close-workspace.md)); 0001 itself is not annotated ([source](../sources/adr-0001-cleanup-never-scheduled.md)). Not a conflict in behaviour: opt-in only.

Related: [Overview](../overview.md), [Backends](backends-herdr-and-hc.md), [Runner](../entities/runner.md)
