---
type: entity
sources: [codebase-dbb3e7d, adr-0007-failures-are-announced, adr-0010-daemon-belongs-to-no-session, adr-0011-the-app-backend, adr-0013-windows-community-hc-only]
updated: 2026-12-23
code_paths: [internal/pane/, internal/wizard/, internal/notify/, internal/shim/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# TUI surfaces: board, wizard, toasts, shim

- **Board** (`internal/pane`, bubbletea): overlay pane `board` with each automation's next run and last status. Keys read from `pane.go`: `j`/`k`/arrows move, `q`/`esc`/`ctrl+c` quit, `r` run now (trigger `manual`), `p` pause/resume, `e` open `$EDITOR` at the entry's line, `c` cleanup, `enter` jump to the last run's workspace and close the board ([source](../sources/codebase-dbb3e7d.md)). The README's key table omits `p`.
- **Wizard** (`internal/wizard`, `add`): plain stdin Q&A appending a validated entry and previewing the next runs (package comment; body not read).
- **Notify** (`internal/notify`): toasts via `herdr notification show`, in every running Herdr session (ADR 0010). `Outcome` toasts only `failed`; `Tick` groups `missed` and `invalid` into one toast per kind (3 names, then "and N more"). Bodies are cut to one line, 200 chars (`bodyLimit`); a toast error is logged once and never fails a run (ADR 0007). A nil `Notifier` is silent.
- **Shim** (`internal/shim`, `install-cli`): writes a `herdr-automations` script that asks `herdr plugin list --json` where the plugin lives on each call, so plugin updates keep working.

## Toast policy (ADR 0007)

`failed`: immediate toast with `--sound request`; `missed`/`invalid`: grouped per tick, no sound; `cancelled`, `skipped`, `done`: none. Only the daemon notifies; the board and manual `run` stay silent by design. An every-minute cron that always fails toasts every minute (accepted; pause it). Unverified: whether a toast persists past a few seconds or shows on reattach. `min_herdr_version` stays 0.8.0 ([ADR 0007](../sources/adr-0007-failures-are-announced.md)). Under hc the panel announces instead ([ADR 0011](../sources/adr-0011-the-app-backend.md)). The board focuses only within its own session ([ADR 0010](../sources/adr-0010-daemon-belongs-to-no-session.md)). Windows does not support the board, toasts or `install-cli` ([ADR 0013](../sources/adr-0013-windows-community-hc-only.md)).

Related: [CLI](cli-entrypoint.md), [Runner](runner.md), [Cleanup](cleanup.md), [App panel](app-panel.md)
