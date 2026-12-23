---
type: entity
sources:
  - codebase-dbb3e7d
updated: 2026-12-23
code_paths:
  - main.go
  - herdr-plugin.toml
  - internal/shim
  - internal/service
  - internal/wizard
  - internal/detach
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# CLI entry point (main.go)

`main.go` dispatches subcommands with a `case` on the first argument: daemon, service (install/uninstall/status), add, list/ls, cleanup (`--dry-run`, `--yes`), run, pause, resume, history, put, rm, seen, pane, install-cli, version ([source](../sources/codebase-dbb3e7d.md)).

`herdr-plugin.toml` (id `dnzzl.automations`, version 0.15.0, min Herdr 0.8.0, platforms linux/macos) declares: a build step (`scripts/install.sh`), a startup hook running `daemon`, actions `run-now` and `install-cli`, and the overlay pane `board` running `pane`.

Helper packages (from their doc comments): `internal/wizard` (`add`: stdin Q&A that appends a validated entry and previews next runs), `internal/shim` (puts the command on PATH, asking Herdr each time where the plugin lives), `internal/service` (launchd / systemd user unit / Windows Run value, so the scheduler runs without a window), `internal/detach` (processes that outlive the starter: `run --bg`, the Windows scheduler).
