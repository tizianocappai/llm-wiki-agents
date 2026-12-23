---
type: concept
sources:
  - adr-0010-the-daemon-belongs-to-no-session
  - adr-0011-the-app-backend
  - readme
  - context
updated: 2026-12-23
---
# Herdr sessions and the daemon

Herdr runs several named sessions per machine, each with its own server and socket. One daemon serves the whole machine (a machine-wide lock lets one start win), and it belongs to no session ([source](../sources/adr-0010-the-daemon-belongs-to-no-session.md)).

- `session: <name>` on an automation makes every Herdr call of that run carry `--session`, for cron, `r` and `run` alike. Without it a run lands in the session of the process running it (for cron, the session that started the daemon).
- The plugin never starts a session; a stopped one fails the run with `server_not_running`. `list` names automations whose session is not running ([source](../sources/readme.md)).
- Failure toasts go to every running session; the daemon exits once no session is running; `workspace_id` belongs to the automation's session; the board's `enter` works only within its own session.
- Under `backend: hc`, `session:` is refused and the login service owns the daemon's lifetime ([source](../sources/adr-0011-the-app-backend.md)).
- Terminology: "session" in the codebase also means a provisioned workspace plus pane; prose should say "Herdr session" for the server notion ([source](../sources/context.md)).

Related: [daemon](../entities/daemon.md), [host-seam-and-backends](host-seam-and-backends.md).
