---
type: decision
sources: [session-2026-11-20-scheduling-limits]
updated: 2026-11-20
status: accepted
decided_by: user
code_paths: [go.mod, internal/schedule]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Decision: keep robfig/cron/v3 for parsing

## Context

`github.com/robfig/cron/v3` has had no release since v3.0.1 in 2020. The project uses only its parser, not its scheduler.

## Options considered

- Write our own parser: rejected. Cron syntax has many corners (`@weekly`, ranges with steps, day-of-month OR day-of-week), and the parser is not where bugs come from.
- Switch to `adhocore/gronx`: rejected. Its day-of-month and day-of-week rule differs from robfig's, so existing files could fire at other times.

## Decision

Keep robfig/cron/v3 pinned at v3.0.1. If a security issue or a Go change breaks it, fork it into the project instead of switching library.

## Consequences

- A fork, if needed, keeps today's parsing behaviour exactly.

## Related

[Schedule](../entities/schedule.md), [Config](../entities/config.md)

> Benchmark fixture: this decision was invented for `bench/fixtures/herdr-automations-decisions`. It is not a decision of the herdr-automations project, and nothing in its repository records it.
