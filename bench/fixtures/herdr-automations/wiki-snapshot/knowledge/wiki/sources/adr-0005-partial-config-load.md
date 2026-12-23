---
type: source
sources:
  - adr-0005-partial-config-load
updated: 2026-12-23
---
# ADR 0005 — a bad entry costs one automation, not all of them

Raw: `raw/docs/adr/0005-partial-config-load.md`. Accepted, 2026-08-25; supersedes behaviour up to v0.4.2.

- Before: `config.Load` returned one error for the whole file, and the daemon stopped scheduling everything.
- Decision: loading is partial. An invalid entry becomes a `config.Diagnostic` (name, starting line, what is wrong); the rest load and run. Only an unparseable file is still an error.
- Why: for a tool promising "it ran while you slept", a silent absence is the worst failure. Line numbers come from decoding through `yaml.Node`, retiring `config.LineOf`.
- Consequences: callers must render `cfg.Invalid` (`list` names them, the board gives a red row, the daemon records one history entry per diagnostic, `run <name>` explains). A duplicate name keeps the first and diagnoses the second. `Config.Automations` means "the ones that will run". **`Save` refuses while `Invalid` is non-empty**, because writing back would delete broken entries (the wizard's read-append-save would have eaten them); refusal chosen over round-tripping raw nodes.
