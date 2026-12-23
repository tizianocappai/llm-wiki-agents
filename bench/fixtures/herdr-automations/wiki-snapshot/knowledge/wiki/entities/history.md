---
type: entity
sources:
  - codebase-dbb3e7d
updated: 2026-12-23
code_paths:
  - internal/history
  - internal/api
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# history and the JSON API

`internal/history` appends one JSONL record per run to `history.jsonl` in the plugin state dir. It is append-only; readers reconstruct the latest state per run ID. Functions: `NewID`, `Append`, `Runs`, `LastRun`, `MarkSeen`, `MarkAllSeen` ([source](../sources/codebase-dbb3e7d.md)).

`internal/api` defines the structs printed by `--json`, the contract the app panel reads; renaming a field breaks the panel (ADR 0011).
