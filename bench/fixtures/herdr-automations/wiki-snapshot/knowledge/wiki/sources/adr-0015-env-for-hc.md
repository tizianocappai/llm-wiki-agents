---
type: source
sources: [adr-0015-env-for-hc]
updated: 2026-12-23
---

# Source: ADR 0015 — a per-automation `env:` through env(1)

Raw file: `raw/docs/adr/0015-env-key-and-env-prefix-for-hc.md` (accepted, 2026-12-09; issue #37).

- Problem: hc starts agents without the user's shell setup, so `#!/usr/bin/env node` agents installed via nvm/fnm/volta/asdf exit 127; `hc run` has no `--env`.
- Decision: optional `env:` string map, `backend: hc` only. The host runs `env -- K=V … agent …` with keys sorted. A whole `$PATH` or `${PATH}` value is replaced once at launch by the scheduler's PATH (`$PATH_OLD` stays literal).
- Diagnostics (other entries still load, per [ADR 0005](adr-0005-partial-config-load.md)): empty name, name with `=` or whitespace, `env:` under `herdr` or `auto`, with `template:`, or on Windows.
- Rejected: launching via `zsh -ic`, auto-detecting version managers.
- Supersedes the "out of scope" `env:` row of [ADR 0008](adr-0008-no-event-triggers.md).

Related: [Config](../entities/config.md), [Backends](../concepts/backends-herdr-and-hc.md), [Host](../entities/host.md)
