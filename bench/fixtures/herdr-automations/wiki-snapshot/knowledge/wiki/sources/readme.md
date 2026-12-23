---
type: source
sources:
  - readme
updated: 2026-12-23
---
# README (raw/README.md)

User-facing documentation of herdr-automations v0.15.0 ("Scheduled tasks for your coding agents": a prompt, a cron line, a fresh git worktree per run). Raw file: `raw/README.md`.

## Content

- **Pitch and boundary**: an automation is one prompt on a clock; no store, no queue, no event triggers; two files only (`automations.yaml`, `history.jsonl`). Nothing leaves the machine.
- **Highlights**: worktree per run on branch `auto/<name>-<timestamp>`; `model:` per automation; wall-clock scheduling that survives sleep (`catch_up_minutes`, default 2 h, else `missed`); overlap guard; MCP attach; self-updating daemon with a file lock; live board; bundled skill; desktop app panel; failure toasts.
- **Install paths**: TUI plugin (`herdr plugin install`, `install-cli` shim), desktop app (`backend: hc`, `service install`, panel mod copied into `~/.config/herdr-app/mods/`), Windows (PowerShell installer, hc only, community-supported).
- **Board keys**: `enter` jump to last run, `r` run now, `e` edit YAML at the line, `c` cleanup, `j`/`k`, `q`.
- **Full entry reference**: `backend`, `paused`, and per entry `name`, `cron`, `repo`, `workspace` (`worktree` default | `root` | `existing`), `session`, `agent`, `model`, `template` (hc only), `prompt` or `workflow`, `mcp_config`, `agent_args`, `env` (hc only, not Windows), `timeout_minutes`, `catch_up_minutes` (-1 = only on time), `close_workspace`, `gate`, `disabled`, plus `workspace_id` for `existing`.
- **Gate**: argv, run in `repo` before provisioning; exit 0 runs, exit 75 skips, anything else or >60 s fails.
- **hc agents**: `claude`, `pi`, `copilot` measured; `codex` assumed, untested; others refused at load. `workflow:` and `session:` are TUI-only.
- **Privacy statement** ("What this does to your machine"): writes the config dir and `~/.local/state/herdr/plugins/dnzzl.automations`; creates `auto/` worktrees and branches; opens no ports; toasts only inside Herdr.
- **FAQ**: wall clock vs timers; same-minute automations both run; worktrees accumulate on purpose; `cleanup` rules (herdr vs hc); multi-step chores go to herdr-workflows; no event triggers.
- **Known gaps**: `env:` tested via argv only; overlap guard is per process (panel `▶` can double-run); resuming one paused automation may record `missed`; space adoption while app closed untested; `close_workspace` tested against fakes; panel finds CLI on PATH or `~/.local/bin`; ~32,000-char entry cap on Windows; panel install requires cloning `main` and `tabs`.

Related: [CONTEXT](context.md), [ADR index of sources](adr-0001-cleanup-is-never-scheduled.md).
