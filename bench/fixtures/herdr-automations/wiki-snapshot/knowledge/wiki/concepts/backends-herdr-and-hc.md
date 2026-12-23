---
type: concept
sources: [codebase-dbb3e7d, readme, adr-0011-the-app-backend, adr-0013-windows-community-hc-only, adr-0015-env-for-hc]
updated: 2026-12-23
code_paths: [internal/host/, internal/config/config.go, internal/hc/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Backends: herdr vs hc

Top-level `backend:` picks where runs launch ([source](../sources/codebase-dbb3e7d.md)):

- **herdr** (default when unset): the Herdr TUI server; toasts, board, `workflow:`, `session:`, any agent kind Herdr supports.
- **hc**: herdr-core behind the desktop app. The two share no agents (ADR 0011). Needs an agent that takes the prompt as an argument (`KindTakesPromptArg`); supports `template:` and `env:`; `workflow:` and `session:` are refused (README).
- **auto**: hc when `hc.Available()`, else herdr (`host.Resolve`).
- **Windows**: `Backend.Effective()` always yields hc; `backend: herdr` is refused at load (ADR 0013, README).

Runner, schedule and history are identical for both; only the [host](../entities/host.md) differs. The daemon fixes the backend at start and restarts if it changes. `env:` is refused under herdr/auto on macOS and Linux, with `template:`, and on Windows (README, ADR 0015).

## Why and how, from the docs

- hc host provisioning copies the app's "New worktree…": `git worktree add` into `~/.herdr/worktrees/<repo>/<slug(branch)>`, then `hc run --bg --keep --no-parent` with labels `herdr.space`, `herdr.tab`, `automation`; the label, not `hc run --name`, is the overlap guard ([ADR 0011](../sources/adr-0011-the-app-backend.md)). Space adoption by label is documented by the app but unproven.
- Unset means herdr so old files do not move to the app on upgrade ([ADR 0011](../sources/adr-0011-the-app-backend.md)); on Windows unset and `auto` mean hc ([ADR 0013](../sources/adr-0013-windows-community-hc-only.md)).
- The daemon under hc is a login service (launchd, systemd user unit, Windows `Run` value); it does not exit with the last session ([ADR 0011](../sources/adr-0011-the-app-backend.md), [README](../sources/readme.md)).
- Under hc, `notify` is a no-op; the panel toasts new `failed`/`missed` entries, so announcements only reach you with a Herdr window open ([ADR 0011](../sources/adr-0011-the-app-backend.md)).
- `env:` exists because hc starts agents without shell setup (nvm/fnm/volta/asdf agents exit 127) ([ADR 0015](../sources/adr-0015-env-for-hc.md)).
- Agents under hc must report state to herdr-core: `claude`, `pi`, `copilot` measured; `codex` assumed; OpenCode does not yet ([README](../sources/readme.md)).

Related: [Host](../entities/host.md), [Daemon](../entities/daemon.md), [App panel](../entities/app-panel.md), [Config](../entities/config.md)
