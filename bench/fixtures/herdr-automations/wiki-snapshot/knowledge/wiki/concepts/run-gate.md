---
type: concept
sources:
  - adr-0014-a-gate-can-skip-a-run
  - readme
updated: 2026-12-23
---
# Run gate

`gate:` is an optional argv list (no shell) executed in `repo` before a run provisions anything ([source](../sources/adr-0014-a-gate-can-skip-a-run.md)).

- Exit 0: the run proceeds.
- Exit 75 (`EX_TEMPFAIL`): recorded `skipped` with `gate: nothing to do (exit 75)`; no workspace, no worktree, no toast.
- Any other exit, a start failure or more than 60 s (fixed): recorded `failed` with the stderr tail, and toasted.

Applies to scheduled runs and manual `run` alike. Stdout is not passed to the prompt. Known limits: the slot is held during the gate with no history entry yet; on timeout only the gate process is killed ([source](../sources/adr-0014-a-gate-can-skip-a-run.md)). The README repeats the rules ([source](../sources/readme.md)).

Related: [run-lifecycle](run-lifecycle.md), [runner](../entities/runner.md), [config](../entities/config.md).
