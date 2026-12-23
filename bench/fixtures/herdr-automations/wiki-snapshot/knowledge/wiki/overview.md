---
type: overview
sources: [codebase-dbb3e7d, readme, context-glossary]
updated: 2026-12-23
code_paths: [".", "internal/", "app/", "docs/adr/"]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Overview

**herdr-automations** is a Go program (module `github.com/DnzzL/herdr-automations`, v0.15.0) that schedules coding-agent prompts for [Herdr](https://herdr.dev): a prompt, a cron line and, by default, a fresh git worktree per run ([source](sources/codebase-dbb3e7d.md)). It is a Herdr plugin (`id = "dnzzl.automations"`, `min_herdr_version = "0.8.0"`, platforms linux and macos in `herdr-plugin.toml`) and also the backend of the Herdr desktop-app panel.

## The shape of it

- **One config file, one log.** `automations.yaml` is the source of truth ([config](entities/config.md)); runs are appended to `history.jsonl` ([history](entities/history.md)); the scheduler's own memory is `schedule.json` in the state dir ([daemon](entities/daemon.md)). No database.
- **Decide, then act.** [schedule](entities/schedule.md) is pure: it returns decisions (`fire`, `missed`, `register`, `paused`) from the wall clock. The [daemon](entities/daemon.md) ticks every 30 s, calls it, and starts runs through the [runner](entities/runner.md).
- **The runner owns the lifecycle** (gate, overlap skip, recording states); everything about driving Herdr sits behind the [host](entities/host.md) seam. Two hosts exist: the Herdr TUI server and herdr-core (`hc`), chosen by the [backend](concepts/backends-herdr-and-hc.md).
- **Front ends over the same files:** the [CLI](entities/cli-entrypoint.md), the [TUI board, wizard and toasts](entities/tui-surfaces.md), and the [desktop-app panel](entities/app-panel.md), which only talks to the CLI's `--json` output.
- **Cleanup is manual** ([cleanup](entities/cleanup.md)): an open workspace is the signal that nobody has read a run.

Vocabulary and run states: [domain language](concepts/domain-language-and-run-states.md) ([CONTEXT.md](sources/context-glossary.md)). Rationale: [ADRs 0001–0015](concepts/design-decisions-adrs.md), all ingested; user-facing behaviour and known gaps: [README](sources/readme.md). Open contradictions are listed on the design-decisions and domain-language pages.

## Scope

An automation is "one prompt on a clock": no sequencing, no event triggers, no queueing (README, CONTRIBUTING, ADR 0008 title). Windows is supported only as the app's backend and by the community (ADR 0013 title).

Related: [Index](index.md), [Domain language](concepts/domain-language-and-run-states.md), [Runner](entities/runner.md), [Host](entities/host.md), [Design decisions](concepts/design-decisions-adrs.md)
