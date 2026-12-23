---
type: source
sources: [adr-0010-daemon-belongs-to-no-session]
updated: 2026-12-23
---

# Source: ADR 0010 — the daemon belongs to no Herdr session

Raw file: `raw/docs/adr/0010-the-daemon-belongs-to-no-session.md` (accepted, 2026-10-19; issue #9).

- Problem: every server's startup hook launches the daemon; the lock winner's session received every cron run, by start order; manual runs landed in the caller's session; the daemon survived its session and failed against a dead socket.
- Decision: still one daemon per machine, but an automation may set `session: <name>`; every Herdr call carries `--session <name>`. A stopped session fails the run with `server_not_running` (the plugin never starts a session). Failure toasts go to every running session. The daemon exits only when no session is running. History records each run's session.
- Rejected: one daemon per session (partitions `history.jsonl` and `schedule.json` between writers, leaves the start-order race).
- Consequences: `workspace_id` belongs to the automation's session; the losing startup hook exits 0; the board focuses only within its own session; no "start the session" flag.

Related: [Daemon](../entities/daemon.md), [Host](../entities/host.md), [Design decisions](../concepts/design-decisions-adrs.md)
