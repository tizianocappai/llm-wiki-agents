---
type: source
sources: [adr-0013-windows-community-hc-only]
updated: 2026-12-23
---

# Source: ADR 0013 — Windows is community-supported and hc-only

Raw file: `raw/docs/adr/0013-windows-is-community-supported-and-hc-only.md` (accepted, 2026-11-04; issue #21).

- Decision: Windows is built, vetted, tested (a `windows-latest` CI job on every push/PR) and released, but the maintainer never runs it by hand; fixes come from contributors.
- On Windows the tool is the desktop app's backend only: missing `backend` and `auto` mean hc; explicit `herdr` is a Diagnostic. TUI, board, toasts, `install-cli` and hwf are unsupported.
- Same contracts, other primitives: the scheduler lock uses `LockFileEx` (locks a byte far past the PID, since Windows locks are mandatory); detached runs use a new process group with no console instead of `Setsid`.
- Rejected: full support including the TUI backend; no Windows build.
- Unix-only tests are behind build tags; contract tests run on both.

Related: [Backends](../concepts/backends-herdr-and-hc.md), [Daemon](../entities/daemon.md), [Design decisions](../concepts/design-decisions-adrs.md)
