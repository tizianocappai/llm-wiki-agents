---
type: entity
sources:
  - codebase-dbb3e7d
  - readme
  - adr-0002-wall-clock-not-timers
  - adr-0007-failures-are-announced
  - adr-0010-the-daemon-belongs-to-no-session
  - adr-0011-the-app-backend
updated: 2026-12-23
code_paths:
  - internal/daemon
  - internal/notify
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# daemon

The long-running scheduler started by the plugin startup hook. Every tick it re-reads `automations.yaml`, asks [schedule](schedule.md) what should happen, and does it through [runner](runner.md) and notify. It re-executes itself when the plugin binary is upgraded (`shouldRelaunch`, `binaryStamp`), and records passed-over and missed occurrences and newly invalid automations ([source](../sources/codebase-dbb3e7d.md)). Tick interval is 30 seconds per ADR 0002 (title read, interval not verified in `daemon.go`).

Per-OS lock files (`lock_unix.go`, `lock_windows.go`) suggest a single-instance lock [inferred]. The `standby` parameter and `noSessionLeft` relate to ADR 0010 "the daemon belongs to no session" [inferred: bodies not read].

`internal/notify` turns run and tick outcomes into Herdr toasts and never lets a toast fail a run (policy in [failure-notifications](../concepts/failure-notifications.md)).

Documented behaviour:

- One daemon per machine, held by a machine-wide lock; it belongs to no Herdr session, exits only when no session is running (TUI-started daemon, `backend: herdr`), and the losing startup hook exits 0 ([source](../sources/adr-0010-the-daemon-belongs-to-no-session.md), see [herdr-sessions-and-daemon](../concepts/herdr-sessions-and-daemon.md)).
- For app users it runs as an OS service (`service install`: launchd, systemd user unit, or a Windows `Run` registry value starting `daemon --standby`). It asks Herdr each tick where the plugin is installed and leaves when that is not its binary, so the service manager relaunches it on the new build; on Windows nothing relaunches a crashed scheduler until next login ([source](../sources/adr-0011-the-app-backend.md), [source](../sources/readme.md)).
- The daemon picks up config edits within 30 seconds; `runner.Busy()` gates re-exec on upgrade ([source](../sources/readme.md), [source](../sources/adr-0006-occurrences-are-dropped-not-queued.md)). Tick = 30 s, wall clock ([source](../sources/adr-0002-wall-clock-not-timers.md)).
