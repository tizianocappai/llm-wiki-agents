---
type: source
sources: [codebase-dbb3e7d]
updated: 2026-12-23
code_paths: [".", "docs/adr/", "CONTEXT.md", "README.md"]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Source: the codebase at dbb3e7d

Reference source for the first code map. The code is **not** copied into `raw/`; this page stands for the repository at commit `dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977` (`release: v0.15.0`).

## What was read

- `main.go` (command dispatch), `herdr-plugin.toml`, `go.mod` (module `github.com/DnzzL/herdr-automations`, Go 1.26; deps: bubbletea, lipgloss, robfig/cron/v3, yaml.v3, x/sys).
- Package doc comments of every package under `internal/` (api, cleanup, config, daemon, detach, hc, herdr, history, host, hostpath, notify, pane, runner, schedule, service, shim, wizard). Read in full: daemon.go, runner.go, host.go, hostpath.go, notify.go; schedule.go and config.go to line 200; cleanup.go to line 75; pane.go key handling.
- `README.md`, `CONTEXT.md`, `CONTRIBUTING.md`, head of `CHANGELOG.md`, `app/RECIPE.md` and `app/mods/automations/main.js` (head), ADR 0001–0015 (titles, status, dates; 0004 and 0011 in part).
- Not read in detail: `internal/host/hc.go` beyond its function list and a few lines, `host/agent.go`, `host/workflow.go`, `internal/wizard/`, `internal/api/` bodies, tests, `scripts/`, `.github/workflows/`, `devenv.*`.

## Repository layout

- `main.go` — CLI entry point.
- `internal/` — 17 packages (see the entity pages).
- `app/` — the Herdr desktop-app panel (JavaScript mod) and its RECIPE.
- `docs/adr/` — 15 ADRs; `docs/*.png|gif` — README images.
- `skills/creating-automations/SKILL.md` — skill teaching coding agents the YAML format.
- `scripts/` — `install.sh`, `install.ps1`, `test-install.ps1`, `dev-app.sh`, `demo/`.
- `.github/workflows/` — `ci.yml`, `release.yml`; `devenv.nix` — dev environment.
- A tracked file named `herdr-automations` sits at the repo root; not opened.

Related: [Overview](../overview.md), [Design decisions](../concepts/design-decisions-adrs.md)
