---
type: source
sources: [adr-0007-failures-are-announced]
updated: 2026-12-23
---

# Source: ADR 0007 — a failure raises a Herdr toast

Raw file: `raw/docs/adr/0007-failures-are-announced.md` (accepted, 2026-09-01).

- Chokepoint: `runner.record` (the only writer of history) is the only caller of `internal/notify`; `daemon.evaluate` calls `notify.Tick` once per tick with all missed and invalid items.
- Policy table: `failed` → immediate toast, `--sound request`; `missed` and `invalid` → toast grouped per tick, no sound; `cancelled`, `skipped`, `done`/`running`/`scheduled` → no toast.
- Transport: `herdr notification show` (one implementation for macOS and Linux, via the ADR 0004 seam), not `osascript`/`notify-send`.
- Only the daemon notifies: `notify.New()` is built once per daemon and threaded through `runner.NewWith`; `runner.New`/`runner.Default` have a nil notifier, so the board and manual `run` stay silent by design.
- Body: `notify.Outcome` truncates to 200 runes, first line only; a sink error is logged once (`sync.Once`) and then dropped, with no latch.
- Accepted pathology: an every-minute cron that always fails toasts every minute; answer is to pause it.
- Reservation: unverified whether a toast persists past a few seconds or is visible on reattach. `min_herdr_version` stays 0.8.0 (`notification show` verified on 0.8.2).

Related: [TUI surfaces](../entities/tui-surfaces.md), [Runner](../entities/runner.md), [Design decisions](../concepts/design-decisions-adrs.md)
