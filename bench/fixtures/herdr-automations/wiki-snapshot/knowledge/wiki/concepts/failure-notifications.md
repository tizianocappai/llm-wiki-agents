---
type: concept
sources:
  - adr-0007-failures-are-announced
  - adr-0011-the-app-backend
  - readme
updated: 2026-12-23
---
# Failure notifications

Only some outcomes raise a Herdr toast ([source](../sources/adr-0007-failures-are-announced.md)):

| Status | Toast |
|---|---|
| `failed` | immediate, sound `request` |
| `missed`, `invalid` | grouped per daemon tick, no sound |
| `cancelled`, `skipped`, `done`, `running`, `scheduled` | none |

`runner.record` is the only caller of `internal/notify`, `daemon.evaluate` calls `notify.Tick` once per tick, and only the daemon notifies (CLI `run` and the board stay silent). Transport is `herdr notification show`; body is the first line, at most 200 runes; sink errors are logged once and dropped. Toasts go to every running Herdr session ([source](../sources/adr-0010-the-daemon-belongs-to-no-session.md)).

Under `backend: hc` the app offers no toast to outside processes, so `notify` is a no-op and the panel toasts new `failed`/`missed` entries while a window is open ([source](../sources/adr-0011-the-app-backend.md)). A gate failure toasts; a gate skip (exit 75) does not ([source](../sources/adr-0014-a-gate-can-skip-a-run.md)).

Unverified (ADR 0007 reservation): whether a toast persists beyond a few seconds, and whether one raised while detached is visible on reattach. A run that fails every minute toasts every minute (accepted; pause it).

Related: [run-lifecycle](run-lifecycle.md), [daemon](../entities/daemon.md).
