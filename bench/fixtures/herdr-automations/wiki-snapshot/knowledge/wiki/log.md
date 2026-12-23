# Log

## [2026-12-23] setup | Wiki initialization

Created the wiki structure and schema (AGENTS.md).

## [2026-12-23] bootstrap | First code map at dbb3e7d

Created the reference source `sources/codebase-dbb3e7d.md`, updated `overview.md`, created 10 entity pages (cli-entrypoint, config, schedule, daemon, runner, host, history, cleanup, tui-surfaces, app-panel) and 3 concept pages (domain-language-and-run-states, backends-herdr-and-hc, design-decisions-adrs), all with `verified_at` dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977. Proposal self-approved (unattended run).

## [2026-12-23] ingest | raw/ batch: README, CONTEXT, ADR 0001-0015

Ingested 17 sources one after another (unattended run, takeaways self-approved): created 17 pages in `sources/` (readme, context-glossary, adr-0001 to adr-0015). Updated concepts design-decisions-adrs, domain-language-and-run-states, backends-herdr-and-hc and entities config, runner, cleanup, daemon, tui-surfaces, host, plus overview and index. Contradictions recorded: `env:` out of scope in ADR 0008 vs added in ADR 0015; CONTEXT.md workspace modes omit `existing`; `skipped` also covers gate skips; `catch_up_minutes: -1` wording. `raw/` untouched.
