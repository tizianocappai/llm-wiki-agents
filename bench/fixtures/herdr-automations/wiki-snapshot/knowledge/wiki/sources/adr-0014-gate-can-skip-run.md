---
type: source
sources: [adr-0014-gate-can-skip-run]
updated: 2026-12-23
---

# Source: ADR 0014 — a gate can skip a run

Raw file: `raw/docs/adr/0014-a-gate-can-skip-a-run.md` (accepted, 2026-11-21; issue #24).

- Decision: optional `gate:` argv list, run by the runner with `cwd` = `repo` before anything is provisioned. Exit 0 continues; exit 75 (`EX_TEMPFAIL`) records `skipped` with reason `gate: nothing to do (exit 75)` and no workspace, worktree or toast; any other exit, timeout or start failure records `failed` with the stderr tail and toasts.
- Fixed 60 s timeout; stdout is not passed to the prompt; `config.Load()` refuses an empty `gate:`. Scheduled runs and `run` (Run now) are both gated.
- Why: argv needs no shell (Windows has none); 75 is the "try again later" convention; a broken gate must fail, never silently skip.
- Rejected: shell string, configurable timeout, gate stdout into the prompt.
- Consequences: manual runs can skip (an error says so); during the gate the run holds its in-flight slot without a history entry, so a second trigger records "previous run still in flight"; on timeout only the gate's own process is killed.

Related: [Runner](../entities/runner.md), [Config](../entities/config.md), [History](../entities/history.md)
