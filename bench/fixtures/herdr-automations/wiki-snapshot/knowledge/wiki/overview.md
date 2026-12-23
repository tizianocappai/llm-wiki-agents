---
type: overview
sources:
  - codebase-dbb3e7d
  - readme
  - context
  - adr-0008-no-event-triggers
  - adr-0011-the-app-backend
updated: 2026-12-23
code_paths:
  - main.go
  - internal/
  - herdr-plugin.toml
  - go.mod
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# Overview

herdr-automations (Go module `github.com/DnzzL/herdr-automations`, Go 1.26) is a plugin for [Herdr](https://herdr.dev) that runs cron-scheduled agent prompts: a prompt (or a delegated herdr-workflows workflow), a cron line and a repo; each run starts an agent in a fresh git worktree or in the repo root ([source](sources/codebase-dbb3e7d.md): `README.md`, `herdr-plugin.toml`).

## How it fits together

- One binary, many subcommands ([cli-main](entities/cli-main.md)): `daemon`, `service`, `add`, `list`, `run`, `pause`, `resume`, `history`, `cleanup`, `put`, `rm`, `seen`, `pane`, `install-cli`, `version`.
- [config](entities/config.md) loads `automations.yaml`, the single source of truth, partially (bad entries become diagnostics).
- [daemon](entities/daemon.md) ticks, asks [schedule](entities/schedule.md) what is due, and hands it to [runner](entities/runner.md).
- [runner](entities/runner.md) owns the run lifecycle and writes [history](entities/history.md); machine-touching work goes through the [host](entities/host.md) seam, which has two backends (herdr TUI server, herdr-core "hc").
- [pane](entities/pane.md) is the TUI board; `app/` is the desktop-app panel, which reads only the CLI's `--json` output.
- [cleanup](entities/cleanup.md) removes finished worktrees, only on explicit request.

Concepts: [run lifecycle](concepts/run-lifecycle.md), [wall-clock scheduling and catch-up](concepts/wall-clock-scheduling.md), [the host seam and backends](concepts/host-seam-and-backends.md), [workspace modes](concepts/workspace-modes.md), [run gate](concepts/run-gate.md), [failure notifications](concepts/failure-notifications.md), [Herdr sessions and the daemon](concepts/herdr-sessions-and-daemon.md), [scope boundaries](concepts/scope-boundaries.md).

## Design stance

The product boundary is "one prompt on a clock": two files (`automations.yaml`, `history.jsonl`), no queue, no event triggers, and no cleanup or reaping behind the user's back; surprises are reported, not resolved ([source](sources/readme.md), [source](sources/adr-0008-no-event-triggers.md)). Fifteen ADRs record the decisions ([sources](sources/adr-0001-cleanup-is-never-scheduled.md) through [0015](sources/adr-0015-env-key-and-env-prefix-for-hc.md)). Two surfaces: the Herdr TUI plugin (backend `herdr`) and the desktop app (backend `hc`, panel mod plus OS login service); Windows is hc-only and community-supported ([source](sources/adr-0011-the-app-backend.md), [source](sources/adr-0013-windows-is-community-supported-and-hc-only.md)).

Domain vocabulary is defined in `CONTEXT.md` ([summary](sources/context.md)) (automation, occurrence, run, trigger, session vs Herdr session, work, diagnostic, decision, candidate, verdict).
