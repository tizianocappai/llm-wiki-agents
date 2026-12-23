---
type: entity
sources: [codebase-dbb3e7d]
updated: 2026-12-23
code_paths: [internal/history/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# History (`internal/history`)

Append-only JSONL, one record per state transition, at `<StateDir>/history.jsonl`; readers rebuild the latest state per run ID ([source](../sources/codebase-dbb3e7d.md)).

- **Statuses:** `scheduled`, `running`, `done`, `failed`, `skipped`, `missed`, `invalid`, `cancelled`. **Triggers:** `cron`, `catchup`, `manual`.
- **Record** carries run ID, automation, trigger, status, time, Herdr session, workspace ID, pane ID, error text and a `Seen` flag.
- API: `NewID`, `Append`, `Runs(automation, limit)`, `LastRun`, `MarkSeen`, `MarkAllSeen`. `MarkSeen` backs the app inbox.
- Written by the [runner](runner.md) and by the [daemon](daemon.md) (`missed`, `invalid`, paused-`skipped`).

Related: [Runner](runner.md), [App panel](app-panel.md), [Domain language](../concepts/domain-language-and-run-states.md)
