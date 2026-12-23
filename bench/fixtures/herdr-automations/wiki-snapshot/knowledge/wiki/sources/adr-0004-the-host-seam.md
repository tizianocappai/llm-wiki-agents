---
type: source
sources: [adr-0004-the-host-seam]
updated: 2026-12-23
---

# Source: ADR 0004 — driving Herdr sits behind a two-method seam

Raw file: `raw/docs/adr/0004-the-host-seam.md` (accepted, 2026-08-25).

- Context: `internal/herdr` was twelve package-level functions called from `runner.Run`; four of ten releases up to v0.4.2 fixed sequencing bugs that tests could not pin.
- Decision: `internal/host` exposes `Provision` and `Do`; error-code knowledge (retry vs agent gone) lives behind them; individual calls are an internal `ops` seam scripted by the package's tests. `runner` is lifecycle only and takes a `host.Host`.
- The prompt/workflow branch became two adapters, not an `if` in the runner.
- Consequences: adding a herdr call touches `ops`, the production adapter and the fake; the adapter embeds `herdr.Client`, leaving `LookPath` (is `hwf` installed) and `HasCode`; `herdr.Focus` and `herdr.ErrGone` stay outside the seam (board jumping).

Related: [Host](../entities/host.md), [Runner](../entities/runner.md), [Design decisions](../concepts/design-decisions-adrs.md)
