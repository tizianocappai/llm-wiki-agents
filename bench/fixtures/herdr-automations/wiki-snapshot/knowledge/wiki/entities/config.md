---
type: entity
sources: [codebase-dbb3e7d, readme, adr-0003-model-names-not-validated, adr-0005-partial-config-load, adr-0009-run-may-share-workspace, adr-0010-daemon-belongs-to-no-session, adr-0011-the-app-backend, adr-0012-successful-run-may-close-workspace, adr-0013-windows-community-hc-only, adr-0014-gate-can-skip-run, adr-0015-env-for-hc]
updated: 2026-12-23
code_paths: [internal/config/, automations.example.yaml]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Config (`internal/config`)

Loads, validates and rewrites `automations.yaml`, "the single source of truth" ([source](../sources/codebase-dbb3e7d.md)). Location: `hostpath.ConfigDir()/automations.yaml`; default dir `~/.config/herdr/plugins/config/dnzzl.automations` (see [host](host.md)).

## Partial load

An entry that fails validation becomes a `Diagnostic` (name, 1-based line, message) in `Config.Invalid`; the other entries still run (ADR 0005). `Automation.Line` lets the board open the editor at the entry.

## Top-level keys

`backend` (`herdr` | `hc` | `auto`; unset means herdr, but always hc on Windows via `Backend.Effective`), `paused`, `automations`.

## Automation keys and defaults

`name`, `cron` (5-field plus `@daily`-style descriptors, `config.CronParser`), `repo`, `workspace` (`worktree` default | `root` | `existing`, which needs `workspace_id`), `agent` (default `claude`), `template` (hc only), `model`, `prompt` xor `workflow` (delegates to `hwf run`), `mcp_config`, `agent_args`, `env` (hc only), `timeout_minutes` (default 60), `catch_up_minutes` (default 120; negative = never), `session`, `close_workspace` (`never` default | `on-success`), `gate` (argv), `disabled`.

- Model names are not validated (ADR 0003), but an agent kind that takes no `--model` is rejected at load (`KindAcceptsModel`).
- Under hc, the agent kind must take its prompt as an argument (`KindTakesPromptArg`).
- Names must be unique (duplicate check in `Load`).
- `edit.go` (`Put`, `Remove`, `SetPaused`) rewrites the YAML through `yaml.Node` helpers, so only the given keys change [inferred: not read in full].

## Rules from the docs

- `Save` refuses while `Invalid` is non-empty, to avoid deleting broken entries; a duplicate name keeps the first and diagnoses the second ([ADR 0005](../sources/adr-0005-partial-config-load.md)).
- `env:` ([ADR 0015](../sources/adr-0015-env-for-hc.md)): hc only; Diagnostic for an empty name, `=` or whitespace in a name, `herdr`/`auto` backend, `template:`, or Windows. Values pass as written; a whole `$PATH`/`${PATH}` is replaced by the scheduler's PATH. [README](../sources/readme.md) adds that values must be absolute (no `~`).
- `gate:` ([ADR 0014](../sources/adr-0014-gate-can-skip-run.md)): present-but-empty is refused.
- `close_workspace: on-success` with `workspace: existing` is refused ([ADR 0012](../sources/adr-0012-successful-run-may-close-workspace.md)).
- On Windows an explicit `backend: herdr` is a Diagnostic ([ADR 0013](../sources/adr-0013-windows-community-hc-only.md)); `session:` is refused under hc ([ADR 0011](../sources/adr-0011-the-app-backend.md)).
- `workspace_id` is required only for `existing` and belongs to the automation's `session` ([ADR 0009](../sources/adr-0009-run-may-share-workspace.md), [ADR 0010](../sources/adr-0010-daemon-belongs-to-no-session.md)).
- `modelFlagKinds` is a known-good list, not a gate: a missing kind is a false rejection ([ADR 0003](../sources/adr-0003-model-names-not-validated.md)).
- The README reference also lists `workflow:` as an alternative to `prompt:`, refused under hc ([README](../sources/readme.md)).

Related: [Schedule](schedule.md), [Runner](runner.md), [Backends](../concepts/backends-herdr-and-hc.md), [Domain language](../concepts/domain-language-and-run-states.md)
