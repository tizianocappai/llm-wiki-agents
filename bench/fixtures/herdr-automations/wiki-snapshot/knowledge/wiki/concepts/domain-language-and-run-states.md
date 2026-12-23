---
type: concept
sources: [codebase-dbb3e7d, context-glossary, readme, adr-0009-run-may-share-workspace, adr-0014-gate-can-skip-run]
updated: 2026-12-23
code_paths: [CONTEXT.md, internal/history/, internal/schedule/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Domain language and run states

From `CONTEXT.md` ([source](../sources/codebase-dbb3e7d.md)); where a word is also Herdr's, Herdr's meaning wins.

- **Automation** — one `automations.yaml` entry (never "job", "task", "schedule"). **Occurrence** — a moment a cron comes due. **Run** — one attempt at one occurrence. **Trigger** — `cron`, `catchup`, `manual`.
- **Session** (in code) — a provisioned workspace plus its pane (`host.Session`). **Herdr session** — Herdr's named server; `session:` in the YAML names this one.
- **Work** — what a run does: an agent taking a prompt, or an hwf delegation.
- **Diagnostic** — an entry that did not load. **Decision** — what `schedule.Plan` returns (`fire`/`missed`/`register`; the code also has `paused`, which CONTEXT.md does not list). **Candidate / Plan / Verdict** — [cleanup](../entities/cleanup.md) vocabulary.

## States

`scheduled` → `running` → `done` | `failed` | `cancelled`. `cancelled` is not a failure: closing the workspace calls a run off. `skipped` = dropped because the previous run was still working (also gate exit 75, and occurrences passed over while paused, per code). `missed` = could not run (asleep past the catch-up window). `invalid` = an entry the scheduler could not read.

## Easy to confuse

- **Workspace mode** (`worktree`|`root`|`existing`) is the request; **workspace** is Herdr's closable thing.
- **Catch-up window** is how late an occurrence may still start; `catch_up_minutes: -1` means "only on time".

## Open contradictions

- **Workspace modes.** [CONTEXT.md](../sources/context-glossary.md) says workspace mode is `worktree` | `root`; the [README](../sources/readme.md) and [ADR 0009](../sources/adr-0009-run-may-share-workspace.md) add `existing`. The glossary looks out of date (not verified against code beyond [config](../entities/config.md)).
- **`skipped`.** CONTEXT.md defines it only as an overlap drop; [ADR 0014](../sources/adr-0014-gate-can-skip-run.md) also records gate exit 75 as `skipped`.
- **`catch_up_minutes: -1`.** CONTEXT.md: "only on time", not "never at all"; the README entry reference says "`-1` never" and the FAQ "pointless late" ([README](../sources/readme.md)). Wording differs; behaviour not checked here.

Related: [Runner](../entities/runner.md), [Schedule](../entities/schedule.md), [History](../entities/history.md), [Config](../entities/config.md)
