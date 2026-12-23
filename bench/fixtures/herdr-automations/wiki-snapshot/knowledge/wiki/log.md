# Log

Append-only. Entry format: `## [YYYY-MM-DD] <setup|bootstrap|ingest|query|lint|doctor> | <title>`

## [2026-12-23] setup | Wiki initialization

## [2026-12-23] bootstrap | First code map at dbb3e7d

Created source codebase-dbb3e7d, updated overview, added 9 entity and 3 concept pages (verified_at dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977). Most function bodies were not read; claims marked [inferred] need checking.

## [2026-12-23] ingest | Batch of raw/ (README, CONTEXT, ADRs 0001-0015)

Ingested 17 sources one after another: readme, context, adr-0001 … adr-0015 (each with a page in `wiki/sources/`). Confirmation step treated as given (unattended run). Created concepts workspace-modes, run-gate, failure-notifications, herdr-sessions-and-daemon, scope-boundaries. Updated entities config, daemon, runner, host, cleanup, concepts run-lifecycle, wall-clock-scheduling, host-seam-and-backends, overview and index. Not touched: entities cli-main, schedule, history, pane (README board keys and `--json` details could still be added). The gate field claim in config is now sourced (was [inferred]). Contradictions recorded: (1) CONTEXT lists workspace modes `worktree`|`root`, README/ADR 0009 add `existing` (workspace-modes, config); (2) ADR 0008 puts `env:` out of scope, ADR 0015 adds it for hc (scope-boundaries); (3) README "no daemon to install" vs `service install` in README/ADR 0011 (scope-boundaries). Claims still marked [inferred] in older pages were not re-verified against code.
