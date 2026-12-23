---
type: entity
sources: [codebase-dbb3e7d]
updated: 2026-12-23
code_paths: [main.go, herdr-plugin.toml, scripts/install.sh]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# CLI entry point and plugin manifest

`main.go` dispatches on `os.Args[1]` ([source](../sources/codebase-dbb3e7d.md)). `Version` is "dev" unless stamped by the release build. A global `--json` flag is stripped before dispatch.

| Command | Does |
|---|---|
| `daemon [--standby]` | run the scheduler ([daemon](daemon.md)); "already running" is not a failure |
| `service install\|uninstall\|status` | login service ([daemon](daemon.md)) |
| `add` | wizard ([TUI surfaces](tui-surfaces.md)) |
| `list`/`ls` [--json] | automations, schedule, last run |
| `run <name> [--bg]` | trigger now (`manual`); `--bg` detaches |
| `pause`/`resume <name\|--all>` | toggle `disabled` / top-level `paused` |
| `history [name] [--json]` | recent runs (JSON limit 200) |
| `put`, `rm <name>` | write / delete one automation (used by the app form) |
| `seen <run-id\|--all>` | mark runs as opened (app inbox) |
| `cleanup` | [cleanup](cleanup.md); flags `--dry-run`, `--yes`/`-y` |
| `pane` | TUI board |
| `install-cli [dir]` | PATH shim, default `~/.local/bin` |
| `version` | print version |

## Plugin manifest (`herdr-plugin.toml`)

- Build: `sh scripts/install.sh` (prebuilt binary into `bin/`).
- Startup: `./bin/herdr-automations daemon`.
- Actions: `run-now` (`run --pick`) and `install-cli`, both in the `workspace` context.
- Pane `board`: overlay running `pane`.

Other repo-level artefacts: `skills/creating-automations/SKILL.md`, `automations.example.yaml` (full key reference), CI in `.github/workflows/` (`ci.yml` on push to main and PRs; `release.yml`).

Related: [Config](config.md), [Daemon](daemon.md), [TUI surfaces](tui-surfaces.md), [App panel](app-panel.md)
