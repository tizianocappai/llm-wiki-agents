# Index

## Overview

- [Overview](overview.md) — what herdr-automations is and how its parts fit · automations.yaml, history.jsonl, daemon, runner, host, backend

## Sources

- [Codebase at dbb3e7d](sources/codebase-dbb3e7d.md) — reference source for the code map, what was and was not read · v0.15.0, dbb3e7d, internal/, herdr-plugin.toml

- [README](sources/readme.md) — user-facing README: pitch, entry reference, FAQ, known gaps · README.md, automations.yaml, gate, env, catch_up_minutes, Known gaps
- [CONTEXT.md glossary](sources/context-glossary.md) — domain language and run states as the project defines them · CONTEXT.md, occurrence, trigger, Diagnostic, cancelled
- [ADR 0001 — cleanup is never scheduled](sources/adr-0001-cleanup-never-scheduled.md) — open workspace is the inbox · internal/cleanup, cleanup, auto/, board c
- [ADR 0002 — wall clock, not timers](sources/adr-0002-wall-clock-not-timers.md) — 30 s Plan on time.Now · schedule.Plan, schedule.State, monotonic clock, missed
- [ADR 0003 — model names not validated](sources/adr-0003-model-names-not-validated.md) — only the kind is checked · KindAcceptsModel, modelFlagKinds, --model
- [ADR 0004 — the host seam](sources/adr-0004-the-host-seam.md) — Provision/Do behind runner · host.Host, ops, herdr.Client, HasCode
- [ADR 0005 — partial config load](sources/adr-0005-partial-config-load.md) — one bad entry costs one automation · Diagnostic, cfg.Invalid, yaml.Node, Save
- [ADR 0006 — occurrences dropped, not queued](sources/adr-0006-occurrences-dropped-not-queued.md) — overlap gives skipped · skipped, in-flight, runner.Busy
- [ADR 0007 — failures are announced](sources/adr-0007-failures-are-announced.md) — toast policy by status · notify.Outcome, notify.Tick, herdr notification show, --sound
- [ADR 0008 — no event triggers](sources/adr-0008-no-event-triggers.md) — 17 Herdr events, none useful; out-of-scope table · [[events]], polling cron, SIGUSR1
- [ADR 0009 — a run may share a workspace](sources/adr-0009-run-may-share-workspace.md) — workspace: existing · workspace_id, fresh tab, case-marked pane ID
- [ADR 0010 — daemon belongs to no session](sources/adr-0010-daemon-belongs-to-no-session.md) — session: key, one daemon per machine · session, --session, server_not_running
- [ADR 0011 — the app backend](sources/adr-0011-the-app-backend.md) — hc as second host, panel talks to CLI · backend, hc run --bg, herdr.space, service install
- [ADR 0012 — successful run may close its workspace](sources/adr-0012-successful-run-may-close-workspace.md) — opt-in close · close_workspace, on-success, hc kill, hc rm
- [ADR 0013 — Windows community, hc-only](sources/adr-0013-windows-community-hc-only.md) — CI-only Windows support · LockFileEx, windows-latest, backend: hc
- [ADR 0014 — a gate can skip a run](sources/adr-0014-gate-can-skip-run.md) — precheck argv, exit 75 · gate, EX_TEMPFAIL, ErrGateSkipped, 60 s
- [ADR 0015 — env: through env(1)](sources/adr-0015-env-for-hc.md) — hc-only env map · env, $PATH, nvm, exit 127

## Entities

- [CLI entry point and plugin manifest](entities/cli-entrypoint.md) — commands dispatched by main.go and the plugin manifest · main.go, herdr-plugin.toml, put, seen, run --bg, install-cli
- [Config](entities/config.md) — automations.yaml loading, partial validation, keys and defaults · Diagnostic, catch_up_minutes, timeout_minutes, workspace, backend
- [Schedule](entities/schedule.md) — pure decision function over the wall clock · Plan, fire, missed, register, paused, catch-up
- [Daemon, detach and login service](entities/daemon.md) — scheduler loop, lock, re-exec and service install · tickInterval, daemon.pid, schedule.json, --standby, launchd, systemd
- [Runner](entities/runner.md) — run lifecycle, overlap guard and gate · Run, gate, exit 75, ErrGateSkipped, close_workspace
- [Host seam and clients](entities/host.md) — Provision/Do/Close, herdr and hc hosts, path resolution · host.Host, auto/ branch, ~/.herdr/worktrees, HERDR_BIN_PATH, StateDir
- [History](entities/history.md) — append-only run log and its statuses · history.jsonl, Record, MarkSeen, Trigger, Status
- [Cleanup](entities/cleanup.md) — manual removal of landed run worktrees · auto/, Verdict, Plan, --dry-run, hcRepos
- [TUI surfaces](entities/tui-surfaces.md) — board keys, wizard, toasts and PATH shim · pane, wizard, notify, bodyLimit, install-cli
- [App panel and JSON contract](entities/app-panel.md) — Herdr app mod and the api package it reads · app/mods/automations, internal/api, RECIPE.md, --json

## Concepts

- [Domain language and run states](concepts/domain-language-and-run-states.md) — vocabulary and state machine of a run · occurrence, trigger, cancelled, skipped, missed, invalid
- [Backends: herdr vs hc](concepts/backends-herdr-and-hc.md) — the two hosts and how `backend:` picks one · backend, auto, hc, Effective, Windows
- [Design decisions (ADRs)](concepts/design-decisions-adrs.md) — the 15 ADRs, key reasoning, open contradictions (env: 0008 vs 0015) · docs/adr, ADR 0001, ADR 0008, ADR 0011, ADR 0015

## Syntheses
