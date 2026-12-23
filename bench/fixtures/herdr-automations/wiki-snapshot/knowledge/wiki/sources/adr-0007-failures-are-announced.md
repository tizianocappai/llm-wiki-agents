---
type: source
sources:
  - adr-0007-failures-are-announced
updated: 2026-12-23
---
# ADR 0007 — a failure raises a Herdr toast

Raw: `raw/docs/adr/0007-failures-are-announced.md`. Accepted, 2026-09-01.

- Context: the plugin never notified; a 3am failure was found only via `history`.
- Decision: `runner.record` (the only writer of history) is the only caller of `internal/notify`. `daemon.evaluate` calls `notify.Tick` once per tick with all missed and invalid entries.
- Policy table: `failed` toasts immediately with `--sound request`; `missed` and `invalid` toast grouped per tick, no sound; `cancelled`, `skipped`, `done`/`running`/`scheduled` never toast.
- Accepted pathology: an every-minute cron that always fails toasts every minute; the answer is to pause it.
- Transport: `herdr notification show` (one seam with ADR 0004, single implementation for macOS and Linux) instead of `osascript` / `notify-send`.
- Why: `record` is the chokepoint so new statuses inherit policy; only the daemon notifies (CLI `run` and the board already show the error); body truncated to 200 runes, first line, rune-boundary; sink errors logged once (`sync.Once`) then dropped, up to 3 s per failed run while Herdr is down; only terminal statuses reach the sink so `Outcome` stays synchronous.
- Reservation: whether a toast persists past a few seconds, or is visible on reattach after a detached session, was not verified; if both are unverified, reopening `osascript` / `notify-send` is justified.
- Consequences: `notify.New()` built once per daemon and passed via `runner.NewWith`; `runner.New`/`Default` have a nil notifier (board and manual `run` silent by design). `min_herdr_version` stays 0.8.0; `notification show` verified on 0.8.2, older versions degrade silently.
