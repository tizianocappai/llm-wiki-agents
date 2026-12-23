---
type: source
sources:
  - adr-0004-the-host-seam
updated: 2026-12-23
---
# ADR 0004 — driving Herdr sits behind a two-method seam

Raw: `raw/docs/adr/0004-the-host-seam.md`. Accepted, 2026-08-25.

- Context: `internal/herdr` was twelve package-level functions called directly by `runner.Run`; four of ten releases up to v0.4.2 fixed sequencing bugs there, none pinnable by tests.
- Decision: `internal/host` exposes `Provision` and `Do`; everything about driving Herdr (which error code means retry, which means the agent is gone) lives behind them. The individual herdr calls are an internal seam (`ops`) scripted by the package's tests. `runner` is lifecycle only and takes a `host.Host`.
- Why: callers and tests cross the same seam, so `runner.Run` is testable end to end against a fake (history trail, cancel vs failure, skip vs queue, in-flight slot). The prompt/workflow branch became two adapters instead of an `if` in the runner.
- Consequences: adding a herdr call touches `ops`, the production adapter and the fake (deliberate friction). `internal/herdr` now exposes methods on a `Client` that the adapter embeds; left are `LookPath` (is `hwf` installed) and `HasCode`. `herdr.Focus` and `herdr.ErrGone` stay outside the seam (board jump, not a run).
