---
type: source
sources:
  - adr-0010-the-daemon-belongs-to-no-session
updated: 2026-12-23
---
# ADR 0010 — the daemon belongs to no Herdr session

Raw: `raw/docs/adr/0010-the-daemon-belongs-to-no-session.md`. Accepted, 2026-10-19 (issue #9).

- Context: Herdr runs several named sessions per machine, each with its own server and socket. Every server's startup hook launches the daemon; the machine-wide lock lets one win, so cron runs landed in whichever session started first. Manual runs landed in the caller's session; when the owning session stopped, the surviving daemon failed every run against a dead socket.
- Decision: still one daemon per machine, but an automation may name `session: <name>`; every Herdr call for that run carries `--session`, whoever triggered it. Without the key, the run goes to the session of the process running it. A non-running session fails the run with Herdr's `server_not_running`; the plugin never starts a session. Failure toasts go to every running session. The daemon exits only when no session is running. History records each run's session.
- Rejected: one daemon per session (partitions `history.jsonl` and `schedule.json` between writers, needs a rule for entries without `session:`, keeps the start-order race).
- Consequences: `workspace_id` for `existing` mode belongs to the automation's session; the losing startup hook exits 0; the board can focus only within its own session (no Herdr API to move an attached client), so it says where to attach. Never add "start the session if missing".
