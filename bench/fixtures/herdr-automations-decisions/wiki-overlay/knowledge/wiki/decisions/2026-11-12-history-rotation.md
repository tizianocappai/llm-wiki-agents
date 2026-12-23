---
type: decision
sources: [session-2026-11-12-history-and-privacy]
updated: 2026-11-12
status: accepted
decided_by: user
code_paths: [internal/history]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Decision: rotate history.jsonl by size

## Context

`history.jsonl` is append-only and never trimmed. A machine with a dozen automations every 15 minutes writes about 1 MB a month, and the board and the panel read the whole file at start.

## Options considered

- SQLite: rejected. It needs cgo or a pure-Go driver that adds several MB to the binary, for a log that is only appended and scanned.
- Time-based retention (drop records older than 90 days): rejected. The panel shows the last run of every automation, and a monthly automation would lose its last run.
- Size-based rotation: chosen.

## Decision

Rotate `history.jsonl` when it passes 10 MB and keep three rotated files (`history.jsonl.1` to `history.jsonl.3`). Readers that need the last run of an automation fall back to the rotated files. Planned for v0.17; not implemented at `dbb3e7d`.

## Consequences

- `MarkSeen` must also work on a record that moved to `history.jsonl.1`.
- At most about 40 MB of history on disk.

## Related

[History](../entities/history.md), [App panel](../entities/app-panel.md)

> Benchmark fixture: this decision was invented for `bench/fixtures/herdr-automations-decisions`. It is not a decision of the herdr-automations project, and nothing in its repository records it.
