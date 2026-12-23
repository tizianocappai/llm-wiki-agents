---
type: entity
sources:
  - codebase-dbb3e7d
  - adr-0004-the-host-seam
  - adr-0009-a-run-may-share-a-workspace
  - adr-0011-the-app-backend
  - adr-0015-env-key-and-env-prefix-for-hc
updated: 2026-12-23
code_paths:
  - internal/host
  - internal/herdr
  - internal/hc
  - internal/hostpath
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# host (and the Herdr clients)

`internal/host` is the two-method seam between a run and the machine: provision a place, then do the work (ADR 0004). Files: `host.go`, `agent.go` (agent work), `workflow.go` (hwf delegation), `hc.go` (herdr-core implementation), `select.go`, `ops.go` ([source](../sources/codebase-dbb3e7d.md)). In `select.go`, `Resolve` settles `auto` to hc when `hc.Available()`, else the herdr TUI server; `For` returns the matching Host.

Clients: `internal/herdr` (thin client over the `herdr` CLI), `internal/hc` (thin client over herdr-core's CLI, the desktop app's backend). `internal/hostpath` finds the herdr binary, config dir, state dir and plugin checkout: Herdr env var first, then asking the herdr CLI, then Herdr's default layout.

Documented rules:

- The production adapter embeds `herdr.Client`; what remains is `LookPath` (is `hwf` installed) and `HasCode`. `herdr.Focus` and `herdr.ErrGone` are outside the seam ([source](../sources/adr-0004-the-host-seam.md)).
- The hc host provisions like the app's "New worktree…": `git worktree add` into `~/.herdr/worktrees/<repo>/<slug(branch)>`, then `hc run --bg --keep --no-parent` with `herdr.space`, `herdr.tab` and `automation` labels; the label is the overlap guard ([source](../sources/adr-0011-the-app-backend.md)).
- In `existing` mode agent names carry the pane ID, case-marked because pane IDs are case-sensitive and agent names are not ([source](../sources/adr-0009-a-run-may-share-a-workspace.md)).
- With `env:` the hc host runs `env -- K=V … agent …`, keys sorted, `$PATH` replaced once by the scheduler's PATH ([source](../sources/adr-0015-env-key-and-env-prefix-for-hc.md)).

See [host seam and backends](../concepts/host-seam-and-backends.md).
