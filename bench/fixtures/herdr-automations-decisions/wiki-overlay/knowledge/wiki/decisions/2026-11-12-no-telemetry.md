---
type: decision
sources: [session-2026-11-12-history-and-privacy]
updated: 2026-11-12
status: accepted
decided_by: user
code_paths: []
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Decision: no telemetry, not even opt-in

## Context

The question was whether usage data (which agents, how often runs fail) would help decide what to build next.

## Options considered

- Opt-in telemetry through PostHog: rejected. The tool starts unattended agents inside private repos, and automation names and prompts often name private repos and customers; even opt-in, one leaked field is too many.
- Anonymous counters only: rejected for the same reason, and because a counter without context does not answer the product questions.

## Decision

herdr-automations sends nothing off the machine, now or later. When we need data from a user, we ask them to paste the `--json` output of `list` or `history` into an issue.

## Consequences

- Product decisions rest on issues and on our own use.

## Related

[CLI entry point](../entities/cli-entrypoint.md), [App panel and JSON contract](../entities/app-panel.md)

> Benchmark fixture: this decision was invented for `bench/fixtures/herdr-automations-decisions`. It is not a decision of the herdr-automations project, and nothing in its repository records it.
