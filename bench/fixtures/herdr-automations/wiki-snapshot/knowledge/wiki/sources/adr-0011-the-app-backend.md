---
type: source
sources: [adr-0011-the-app-backend]
updated: 2026-12-23
---

# Source: ADR 0011 — the Herdr app is a second host

Raw file: `raw/docs/adr/0011-the-app-backend.md` (accepted, 2026-10-30; issue #36).

- Context: the desktop app runs terminals in herdr-core (`hc`), has JS mods and no plugin manifest or `[[startup]]`; a mod lives only while the window is open.
- Decisions: (1) `host.NewHC()` implements the same `Provision`/`Do`; `backend: herdr | hc | auto` (`auto` = hc when `hc server status` answers; unset = herdr so old files do not move on upgrade). (2) the hc host copies the app's "New worktree…": `git worktree add` into `~/.herdr/worktrees/<repo>/<slug(branch)>`, then `hc run --bg --keep --no-parent` with labels `herdr.space`, `herdr.tab`, `automation`. (3) the daemon is an OS service (launchd / systemd user unit) that follows `install-cli` and leaves when the plugin binary changes. (4) the panel's only seam is the CLI (`… --json` via `exec`, watches the config folder; `read` events in `history.jsonl`). (5) `session:` is refused under hc; the exit-with-last-session rule applies only to TUI-started daemons. (6) under hc `notify` is a no-op; the panel toasts new `failed`/`missed` entries.
- Rejected: `herdr-app do space.new`, a scheduler in the mod, a TypeScript rewrite (mods run in QuickJS), `hc run --name` as overlap guard (label stays the guard).
- Cleanup under hc is stricter: dirty worktrees kept; a branch lands only if every commit is elsewhere.
- Unproven: space adoption by label, window open and closed.

Related: [Backends](../concepts/backends-herdr-and-hc.md), [App panel](../entities/app-panel.md), [Host](../entities/host.md)
