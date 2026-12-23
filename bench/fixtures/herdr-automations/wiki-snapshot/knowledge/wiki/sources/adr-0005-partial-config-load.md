---
type: source
sources: [adr-0005-partial-config-load]
updated: 2026-12-23
---

# Source: ADR 0005 — a bad entry costs one automation, not all of them

Raw file: `raw/docs/adr/0005-partial-config-load.md` (accepted, 2026-08-25; supersedes behaviour up to v0.4.2).

- Decision: loading is partial. An invalid entry becomes a `config.Diagnostic` (name, start line, problem); the rest load. Only an unparseable file is an error.
- Why: a silent absence is the worst failure for "it ran while you slept". Line numbers come from decoding through `yaml.Node` (retired `config.LineOf`).
- Consequences: frontends must render `cfg.Invalid` — `list`, the board (red row), the daemon (one history entry per diagnostic, not per tick) and `run <name>` all do. A duplicate name keeps the first and diagnoses the second. `Config.Automations` means "the ones that will run".
- `Save` refuses while `Invalid` is non-empty, because it would delete the broken entries (the wizard's read-append-save would have eaten one).

Related: [Config](../entities/config.md), [Design decisions](../concepts/design-decisions-adrs.md)
