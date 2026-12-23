---
type: decision
sources: [session-2026-11-20-scheduling-limits]
updated: 2026-11-20
status: accepted
decided_by: user
code_paths: [internal/runner, internal/schedule]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Decision: no global cap on parallel runs

## Context

A user with 14 automations at 09:00 saw 14 agents start in the same minute and asked for a `max_parallel` setting.

## Options considered

- A `max_parallel` key with a queue for the runs over the cap: rejected. A queue is what ADR 0006 refuses for one automation, and it would start runs at times the file doesn't say.
- A `max_parallel` key that skips the runs over the cap: rejected. Which runs get skipped would depend on the order of the file.

## Decision

No global cap. The answer to a pile-up is to stagger the cron lines (`0 9`, `5 9`, `10 9`). The wizard may suggest a staggered minute later. Revisit if users report more than 20 automations due in the same minute.

## Consequences

- The overlap guard stays per automation.

## Related

[Runner](../entities/runner.md), [Schedule](../entities/schedule.md), [ADR 0006](../sources/adr-0006-occurrences-dropped-not-queued.md)

> Benchmark fixture: this decision was invented for `bench/fixtures/herdr-automations-decisions`. It is not a decision of the herdr-automations project, and nothing in its repository records it.
