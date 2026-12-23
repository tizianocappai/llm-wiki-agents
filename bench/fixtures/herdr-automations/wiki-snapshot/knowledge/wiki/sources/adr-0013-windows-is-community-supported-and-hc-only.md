---
type: source
sources:
  - adr-0013-windows-is-community-supported-and-hc-only
updated: 2026-12-23
---
# ADR 0013 — Windows is community-supported and hc-only

Raw: `raw/docs/adr/0013-windows-is-community-supported-and-hc-only.md`. Accepted, 2026-11-04 (issue #21).

- Context: the app and `hc` run on Windows x86_64, but the plugin did not build (`flock`, `Setsid`). The maintainer has no Windows machine.
- Decisions: (1) community-supported: built, vetted, tested by a `windows-latest` CI job on every push and PR, and released, but never tried by hand; bugs are fixed when a contributor brings a fix or failing test; a manual checklist covers what CI cannot. (2) On Windows the plugin is the app's backend only: `backend: hc` is the only one; missing `backend` and `auto` mean hc; explicit `herdr` is a Diagnostic. TUI features unsupported. (3) Same contracts, other primitives: scheduler lock via `LockFileEx` (mandatory locks, so it locks a byte far past the PID); detached runs in their own process group with no console instead of `Setsid`.
- Rejected: full support including TUI; no Windows build.
- Consequences: Windows breakage fails CI; release notes promise nothing about Windows fixes; Unix-only tests are guarded by build tags, contract tests run on both.
