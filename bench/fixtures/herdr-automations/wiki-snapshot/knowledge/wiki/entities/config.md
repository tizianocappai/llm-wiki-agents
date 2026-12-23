---
type: entity
sources:
  - codebase-dbb3e7d
  - readme
  - adr-0003-model-names-are-not-validated
  - adr-0005-partial-config-load
  - adr-0009-a-run-may-share-a-workspace
  - adr-0012-a-successful-run-may-close-its-workspace
  - adr-0014-a-gate-can-skip-a-run
  - adr-0015-env-key-and-env-prefix-for-hc
updated: 2026-12-23
code_paths:
  - internal/config
  - automations.example.yaml
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# config

Loads and validates `automations.yaml`; wizard, pane and daemon read or rewrite it. Loading is partial: an invalid entry becomes a Diagnostic and the rest still runs (ADR 0005) ([source](../sources/codebase-dbb3e7d.md)). `edit.go` rewrites the file.

Fields seen in `automations.example.yaml`: name, cron, repo, workspace (`worktree`|`root`), session (a Herdr session), agent, model, prompt or workflow, mcp_config, timeout_minutes, env (hc backend only, not Windows), catch_up_minutes, close_workspace (`never`, `on-success`), disabled. Model names are not validated (ADR 0003). `select.go` in host uses a `config.Backend` type with values `auto`, `herdr`, `hc`. The gate (ADR 0014) is the `gate:` argv field, see [run-gate](../concepts/run-gate.md).

## Documented validation rules

The full field list is in [the README](../sources/readme.md) (adds `workspace: existing` with `workspace_id`, `template`, `agent_args`, `gate`, top-level `backend` and `paused`).

- Partial load: a failing entry becomes a `Diagnostic` (name, line, reason); a duplicate name keeps the first; only an unparseable file is an error. `Save` refuses while `Invalid` is non-empty, so the wizard cannot delete broken entries ([source](../sources/adr-0005-partial-config-load.md)).
- `model:` is not validated, but the agent kind must accept `--model` (`KindAcceptsModel`, allowlist `modelFlagKinds`, a known-good list rather than a gate) ([source](../sources/adr-0003-model-names-are-not-validated.md)).
- `workspace: existing` requires `workspace_id`; `close_workspace: on-success` is refused with it ([source](../sources/adr-0009-a-run-may-share-a-workspace.md), [source](../sources/adr-0012-a-successful-run-may-close-its-workspace.md)).
- `gate:` present but empty is refused ([source](../sources/adr-0014-a-gate-can-skip-a-run.md)).
- `env:` (hc only): diagnostic for an empty name, a name with `=` or whitespace, use under `herdr`/`auto`, with `template:`, or on Windows ([source](../sources/adr-0015-env-key-and-env-prefix-for-hc.md)). Under hc, unsupported agent kinds, `workflow:` and `session:` are refused; on Windows an explicit `backend: herdr` is refused ([source](../sources/readme.md), [source](../sources/adr-0013-windows-is-community-supported-and-hc-only.md)).

## Open contradictions

- The README's `workspace:` reference shows `existing` ([source](../sources/readme.md)) while the glossary lists only `worktree` and `root` ([source](../sources/context.md)); see [workspace-modes](../concepts/workspace-modes.md).

Related: [schedule](schedule.md), [host](host.md).
