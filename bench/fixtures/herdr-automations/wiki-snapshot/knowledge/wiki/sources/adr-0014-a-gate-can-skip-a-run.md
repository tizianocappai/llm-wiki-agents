---
type: source
sources:
  - adr-0014-a-gate-can-skip-a-run
updated: 2026-12-23
---
# ADR 0014 — a gate can skip a run

Raw: `raw/docs/adr/0014-a-gate-can-skip-a-run.md`. Accepted, 2026-11-21 (#24).

- Context: some chores matter only when something is true; without a precheck the automation provisions a workspace and spends agent quota to find nothing to do.
- Decision: optional `gate:` argv list, run by the runner in `repo` before provisioning. Exit 0 continues; exit 75 (`EX_TEMPFAIL`) records `skipped` with reason `gate: nothing to do (exit 75)`, with no workspace, worktree or toast; any other exit, a timeout or a start failure records `failed` with the stderr tail and toasts. Fixed 60 s timeout; stdout is not passed to the prompt; `config.Load()` refuses an empty `gate:`. Scheduled runs and `run` (Run now) are both gated.
- Why: argv needs no shell (Windows has none); 75 is the existing "try later" convention; a broken gate must fail, not silently skip; a skipped run costs one process.
- Rejected: shell string, configurable timeout, passing stdout to the prompt.
- Consequences: manual "Run now" can skip (bypass is a possible follow-up) and the CLI returns an error saying so; skipped runs appear in history; during the gate (up to 60 s) the run holds its in-flight slot without a history entry, so a second trigger records "previous run still in flight"; on timeout only the gate's own process is killed, children (e.g. a `sh -c` pipeline) may outlive it.
