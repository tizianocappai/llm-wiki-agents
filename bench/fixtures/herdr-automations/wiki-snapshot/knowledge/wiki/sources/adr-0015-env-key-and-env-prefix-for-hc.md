---
type: source
sources:
  - adr-0015-env-key-and-env-prefix-for-hc
updated: 2026-12-23
---
# ADR 0015 — a per-automation `env:` through env(1)

Raw: `raw/docs/adr/0015-env-key-and-env-prefix-for-hc.md`. Accepted, 2026-12-09 (#37).

- Context: hc starts agents without the user's shell setup; an agent with an `#!/usr/bin/env node` shebang installed via nvm, fnm, volta or asdf exits 127 (`env: node: No such file or directory`). `hc run` has no `--env`.
- Decision: optional `env:` string-to-string map, `backend: hc` only. The host runs `env -- K=V … agent …` with sorted keys. A whole `$PATH` or `${PATH}` value is replaced once, at launch, by the scheduler's PATH (`$PATH_OLD` stays literal).
- `config.Load()` emits a Diagnostic (other entries still load, ADR 0005) for an empty name, a name with `=` or whitespace, `env:` under `herdr` or `auto`, `env:` with `template:`, or `env:` on Windows (no `env` command, ADR 0013).
- Why: the user states the one fact only they know; nothing runs in a shell; `--` lets names starting with `-` through; a template is an hc name, not an executable.
- Rejected: launching via `zsh -ic` (slow, fragile, quoting hazard); auto-detecting version managers.
