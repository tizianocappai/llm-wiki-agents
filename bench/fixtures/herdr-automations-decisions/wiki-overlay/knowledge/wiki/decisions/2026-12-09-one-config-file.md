---
type: decision
sources: [session-2026-12-09-config-split]
updated: 2026-12-09
status: accepted
decided_by: user
code_paths: [internal/config]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Decision: one automations.yaml, no include

## Context

A user runs 31 automations across 6 repos and asked to keep one file per repo, either with an `include:` key or with a `conf.d/` folder.

## Options considered

- An `include:` key: rejected. `Save` rewrites the file from its YAML node to keep comments; with includes it would have to decide which file an edited entry goes back to, and the wizard and the panel would write into files the user did not open.
- A `conf.d/` folder read in name order: rejected. Two files could define the same automation name, and which one wins would depend on file names.

## Decision

One `automations.yaml`. A user who wants per-repo files can generate it with a script; the `name` of each entry stays the unique key. Revisit after v1.0 if more than five users ask.

## Consequences

- `config.Load` keeps reading one path.

## Related

[Config](../entities/config.md), [ADR 0005](../sources/adr-0005-partial-config-load.md)

> Benchmark fixture: this decision was invented for `bench/fixtures/herdr-automations-decisions`. It is not a decision of the herdr-automations project, and nothing in its repository records it.
