---
type: entity
sources: [codebase-dbb3e7d, readme, adr-0002-wall-clock-not-timers, adr-0006-occurrences-dropped-not-queued, adr-0010-daemon-belongs-to-no-session, adr-0011-the-app-backend, adr-0013-windows-community-hc-only]
updated: 2026-12-23
code_paths: [internal/daemon/, internal/detach/, internal/service/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Daemon, detach and login service

## Daemon (`internal/daemon`)

The long-running scheduler ([source](../sources/codebase-dbb3e7d.md)). `tickInterval = 30s`; each tick it re-reads `automations.yaml`, calls [`schedule.Plan`](schedule.md), records `missed`/`paused` occurrences, starts each `fire` in a goroutine through the [runner](runner.md), and records each broken entry once as `invalid`. A config load error leaves the schedule untouched. Config edits are picked up within about 30 s.

- **Lock:** an OS file lock on `daemon.pid` in the state dir (not the PID inside it), so a daemon killed with Herdr leaves no stale lock. `--standby` waits (polling each tick) instead of failing.
- **State:** `schedule.json` in the state dir (`last_occurrence`, `invalid`).
- **Backend** is settled once at start (`host.Resolve`); editing `backend:` restarts the daemon. Toasts exist only under the herdr backend; under hc the app panel announces failures from history ([notify](tui-surfaces.md)).
- **Self-update:** it re-executes itself when its binary's stamp changes; a service-started daemon instead exits so launchd/systemd relaunches it when Herdr reports a different installed binary (not on Windows).
- **Lifetime (ADR 0010):** one daemon serves every Herdr session. A TUI-started daemon on the herdr backend exits when no Herdr session is running and no run is in flight; the login service never does.

## Detach (`internal/detach`)

Starts processes that outlive their parent: `run --bg`, the Windows login scheduler and its re-exec.

## Service (`internal/service`)

`service install|uninstall|status`: a launchd agent (label `dev.dnzzl.herdr-automations`) on macOS, a systemd user unit on Linux, a `Run` registry value on Windows. It exists because the Herdr app has no plugin startup hook and a scheduler must fire with no window open (package comment, ADR 0011).

## Rationale from the docs

- One daemon per machine, owned by no Herdr session; it exits only when no session runs (TUI-started, `backend: herdr`); the losing startup hook exits 0 ([ADR 0010](../sources/adr-0010-daemon-belongs-to-no-session.md)).
- The login-service daemon asks Herdr every tick where the plugin is installed and leaves when that is not its binary; launchd relaunches it through the shim, within 30 s of a plugin update ([ADR 0011](../sources/adr-0011-the-app-backend.md), [README](../sources/readme.md)).
- Windows: lock via `LockFileEx` on a byte far past the PID; detached runs use a process group, not `Setsid`; nothing relaunches a crashed scheduler until next login ([ADR 0013](../sources/adr-0013-windows-community-hc-only.md), [README](../sources/readme.md)).
- Config edits are picked up within 30 s ([README](../sources/readme.md)); `schedule.State` persists so a restart does not replay ([ADR 0002](../sources/adr-0002-wall-clock-not-timers.md)); it checks `runner.Busy()` before re-exec ([ADR 0006](../sources/adr-0006-occurrences-dropped-not-queued.md)).

Related: [Schedule](schedule.md), [Runner](runner.md), [Backends](../concepts/backends-herdr-and-hc.md), [CLI](cli-entrypoint.md)
