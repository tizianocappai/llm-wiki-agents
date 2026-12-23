---
type: source
sources:
  - adr-0011-the-app-backend
updated: 2026-12-23
---
# ADR 0011 — the Herdr app is a second host, and the panel only talks to the CLI

Raw: `raw/docs/adr/0011-the-app-backend.md`. Accepted, 2026-10-30.

- Context: the desktop app (`herdr-app`) runs terminals in herdr-core (`hc`), extends via JS mods, has no plugin manifest or `[[startup]]`; it shares no agents with the TUI. A mod lives only while the window is open; a scheduler must fire at 3am.
- Decisions:
  1. A second `host.Host` (`host.NewHC()`) with the same `Provision`/`Do`. `backend: herdr | hc | auto` (`auto` = hc when `hc server status` answers); unset means herdr so old files do not move on upgrade. Cleanup reads worktrees from git and "open" from `hc ls`, and is stricter (dirty worktrees kept; a branch lands only if every commit is on another branch or remote, #36).
  2. The hc host copies the app's "New worktree…": `git worktree add` into `~/.herdr/worktrees/<repo>/<slug(branch)>`, then `hc run --bg --keep --no-parent --label herdr.space=… --label herdr.tab=… --label automation=<name> -- <agent> <prompt>`; the app adopts the unknown space id as a new space.
  3. The daemon is an OS service (`service install`: launchd on macOS, systemd user unit on Linux), replacing `[[startup]]`; it asks Herdr each tick where the plugin is installed and leaves if that is not its binary, so launchd relaunches the new build.
  4. The panel's only seam is the CLI (`--json` via `exec`, watching the config folder); it never parses YAML or cron. Inbox read state is a `read` event in `history.jsonl`.
  5. `session:` (ADR 0010) is refused under `backend: hc`; the exit-with-last-session rule applies only to a TUI-started daemon on `backend: herdr`.
  6. Under hc, `notify` is a no-op; the panel toasts new `failed`/`missed` entries (policy from ADR 0007).
- Rejected: `herdr-app do space.new` (needs an open window, no labels), a scheduler inside the mod, rewriting the daemon in TypeScript (QuickJS, no Node APIs), `hc run --name` as the overlap guard (a finished agent keeps its name; the label stays the guard).
- Consequences: announcements under hc reach you only with a window open (the inbox count covers the rest); space adoption by label is documented by the app but unproven here.
