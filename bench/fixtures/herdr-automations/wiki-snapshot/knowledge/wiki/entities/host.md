---
type: entity
sources: [codebase-dbb3e7d, adr-0004-the-host-seam, adr-0009-run-may-share-workspace, adr-0010-daemon-belongs-to-no-session, adr-0012-successful-run-may-close-workspace, adr-0015-env-for-hc]
updated: 2026-12-23
code_paths: [internal/host/, internal/herdr/, internal/hc/, internal/hostpath/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Host seam and its clients

## `internal/host`

The seam between a run and the machine it happens on (ADR 0004). `Host` has `Provision(a) Session`, `Do(session, a, timeout)` and `Close(session, a)`; `Session` = `WorkspaceID`, `PaneID`, `HerdrSession` ([source](../sources/codebase-dbb3e7d.md)). `ErrCancelled` marks a workspace closed mid-run.

- **herdr host** (`New()`, `host.go`): `worktree` mode creates branch `auto/<slug(name)>-<YYYYMMDD-HHMM>`; `root` creates a workspace on the repo; `existing` adds a tab to `workspace_id`. Workspace label `auto: <name>`. Agent names are slugged to at most 32 chars; in `existing` mode the pane ID prefixes the name so open tabs do not collide. Default timings: pane ready 2 min, wait slice 30 s, status poll 2 s, prompt settle 20 s (last attempt 30 s), workflow poll 5 s. `Close` leaves a workspace whose agent is `blocked`.
- **Work adapters:** `agentWork` (an agent takes the prompt) and `hwfWork` (`hwf run <name>`, from `workflow:`); both answer "did it work?".
- **hc host** (`hc.go`, ADR 0011): mirrors the app's "New worktree…": `git worktree add` into `~/.herdr/worktrees/<repo folder>/<branch with slashes as dashes>`, same `auto/…` branch naming; `env:` becomes an `env -- K=V … agent` prefix with `$PATH` replaced by the scheduler's PATH.
- **Selection** (`select.go`): `Resolve(backend)` and `For(backend)`; see [backends](../concepts/backends-herdr-and-hc.md).

## `internal/herdr`, `internal/hc`

Thin clients over the `herdr` CLI (`Client` methods: WorktreeCreate, WorkspaceCreate, TabCreate, AgentStart/Submit/Status/Wait, WorkspaceClose, Focus, NotificationShow, RunningSessions…) and over herdr-core's `hc` CLI. Everything goes through the CLI; no private hooks (README).

## `internal/hostpath`

"Where is it": `Bin()` (HERDR_BIN_PATH if the file is usable, else `herdr`), `HCBin()` (HC_BIN, PATH, `~/.local/bin/hc`, on Windows also `herdr-core`), `ConfigDir()` (HERDR_PLUGIN_CONFIG_DIR, else `herdr plugin config-dir dnzzl.automations`, else `~/.config/herdr/plugins/config/dnzzl.automations`), `StateDir()` (HERDR_PLUGIN_STATE_DIR, else `~/.local/state/herdr/plugins/dnzzl.automations`), `Root()`, `InstalledBinary()`.

## Rationale from the docs

- Why the seam exists: sequencing bugs in the old `runner.Run` could not be pinned by tests; adding a herdr call means touching `ops`, the production adapter and the fake (deliberate friction); `herdr.Focus` and `herdr.ErrGone` stay outside it ([ADR 0004](../sources/adr-0004-the-host-seam.md)).
- `existing` mode: fresh tab per run, agent name carries the case-marked pane ID (pane IDs are case-sensitive, agent names are not); no create-if-missing ([ADR 0009](../sources/adr-0009-run-may-share-workspace.md)).
- Close: herdr `workspace close <id>`; hc `hc kill` then `hc rm`; a killed hc terminal reads as cancelled ([ADR 0012](../sources/adr-0012-successful-run-may-close-workspace.md)).
- `env:` under hc is `env -- K=V … agent …`, keys sorted ([ADR 0015](../sources/adr-0015-env-for-hc.md)). `session:` is passed as `--session <name>` on herdr ([ADR 0010](../sources/adr-0010-daemon-belongs-to-no-session.md)).

Related: [Runner](runner.md), [Backends](../concepts/backends-herdr-and-hc.md), [Cleanup](cleanup.md), [Config](config.md)
