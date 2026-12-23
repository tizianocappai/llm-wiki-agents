# Index

Catalog of all wiki pages. Updated on every ingest.

## Overview

- [Overview](overview.md) — what herdr-automations is and how its parts fit together

## Sources

- [Codebase at dbb3e7d](sources/codebase-dbb3e7d.md) — reference snapshot of the code at v0.15.0
- [README](sources/readme.md) — user docs: install paths, entry reference, FAQ, known gaps
- [CONTEXT](sources/context.md) — domain glossary and run states
- [ADR 0001](sources/adr-0001-cleanup-is-never-scheduled.md) — cleanup is never scheduled
- [ADR 0002](sources/adr-0002-wall-clock-not-timers.md) — scheduler reads the wall clock, no timers
- [ADR 0003](sources/adr-0003-model-names-are-not-validated.md) — model names pass through unvalidated
- [ADR 0004](sources/adr-0004-the-host-seam.md) — two-method host seam
- [ADR 0005](sources/adr-0005-partial-config-load.md) — a bad entry costs one automation
- [ADR 0006](sources/adr-0006-occurrences-are-dropped-not-queued.md) — overlaps are skipped, not queued
- [ADR 0007](sources/adr-0007-failures-are-announced.md) — which statuses raise a toast
- [ADR 0008](sources/adr-0008-no-event-triggers.md) — no event triggers, and what else stays out
- [ADR 0009](sources/adr-0009-a-run-may-share-a-workspace.md) — `workspace: existing`
- [ADR 0010](sources/adr-0010-the-daemon-belongs-to-no-session.md) — one daemon, per-automation `session:`
- [ADR 0011](sources/adr-0011-the-app-backend.md) — the hc backend, service, panel
- [ADR 0012](sources/adr-0012-a-successful-run-may-close-its-workspace.md) — `close_workspace: on-success`
- [ADR 0013](sources/adr-0013-windows-is-community-supported-and-hc-only.md) — Windows support policy
- [ADR 0014](sources/adr-0014-a-gate-can-skip-a-run.md) — `gate:` precheck
- [ADR 0015](sources/adr-0015-env-key-and-env-prefix-for-hc.md) — `env:` for hc

## Entities

- [cli-main](entities/cli-main.md) — CLI entry point, plugin manifest, wizard, shim, service
- [config](entities/config.md) — automations.yaml loading, partial validation, validation rules
- [schedule](entities/schedule.md) — pure what-is-due-now decisions
- [daemon](entities/daemon.md) — scheduler loop with side effects, notify, service
- [runner](entities/runner.md) — one run end to end
- [host](entities/host.md) — host seam, herdr and hc clients, hostpath
- [history](entities/history.md) — JSONL run log and --json API
- [cleanup](entities/cleanup.md) — explicit worktree reaping and its rules
- [pane](entities/pane.md) — TUI board and desktop app panel

## Concepts

- [run-lifecycle](concepts/run-lifecycle.md) — run states, triggers, skipped/missed
- [wall-clock-scheduling](concepts/wall-clock-scheduling.md) — no timers, catch-up window
- [host-seam-and-backends](concepts/host-seam-and-backends.md) — two-method seam, herdr vs hc, Windows
- [workspace-modes](concepts/workspace-modes.md) — worktree / root / existing, the unread signal, close on success
- [run-gate](concepts/run-gate.md) — `gate:` precheck, exit 75 skips
- [failure-notifications](concepts/failure-notifications.md) — which statuses toast
- [herdr-sessions-and-daemon](concepts/herdr-sessions-and-daemon.md) — `session:` and the machine-wide daemon
- [scope-boundaries](concepts/scope-boundaries.md) — what the plugin refuses to be

## Syntheses
