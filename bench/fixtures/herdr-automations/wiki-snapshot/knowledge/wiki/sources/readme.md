---
type: source
sources: [readme]
updated: 2026-12-23
---

# Source: README.md

Raw file: `raw/README.md` (user-facing README of herdr-automations, mentions release 0.15.0).

## Takeaways

- Pitch: a prompt, a cron line and a fresh git worktree per run (`auto/<name>-<timestamp>`); one YAML file plus an append-only run log; nothing leaves the machine.
- Scope line: "An automation is one prompt on a clock" — not a sequencer; multi-step chores go to a herdr-workflows workflow via `workflow: <name>`.
- Two front ends: Herdr TUI (plugin, board, wizard) and the desktop app (`backend: hc`, panel, login service). Windows is the app's backend only, community-supported ([ADR 0013](adr-0013-windows-community-hc-only.md)).
- Full entry reference: `backend`, `paused`, `name`, `cron`, `repo`, `workspace` (worktree|root|existing), `workspace_id`, `session`, `agent`, `model`, `template`, `prompt`/`workflow`, `mcp_config`, `agent_args`, `env`, `timeout_minutes`, `catch_up_minutes`, `close_workspace`, `gate`, `disabled`.
- `gate:` is an argv run in `repo` before anything is provisioned: exit 0 runs, exit 75 skips, anything else (or >60 s) fails ([ADR 0014](adr-0014-gate-can-skip-run.md)).
- `env:` (hc only, not Windows, not with `template:`) runs the agent as `env K=V … agent …`; `$PATH` is replaced once by the scheduler's PATH ([ADR 0015](adr-0015-env-for-hc.md)). Under hc the agent must report state to herdr-core: `claude`, `pi`, `copilot` measured, `codex` assumed.
- Catch-up: wall-clock loop; `catch_up_minutes` default 2 hours, `-1` = only on time; older occurrences recorded `missed`.
- `cleanup` removes only worktrees whose branch is an ancestor of the default branch; stricter under hc; never scheduled ([ADR 0001](adr-0001-cleanup-never-scheduled.md)).
- Honest side-effects list: writes to the plugin config dir and `~/.local/state/herdr/plugins/dnzzl.automations`; launchd plist `dev.dnzzl.herdr-automations.plist` or systemd unit for `service install`; Windows `HKCU\...\Run` value.
- Known gaps listed: overlap guard is per process (panel `▶` can double-run), resuming one paused automation may record `missed`, `close_workspace` only tested against fakes, `env:` untested on real nvm, Windows prompt limit ~32,000 characters.

Related: [Overview](../overview.md), [Config](../entities/config.md), [Design decisions](../concepts/design-decisions-adrs.md)
