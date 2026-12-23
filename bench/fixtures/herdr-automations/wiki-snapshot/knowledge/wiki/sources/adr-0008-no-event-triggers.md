---
type: source
sources:
  - adr-0008-no-event-triggers
updated: 2026-12-23
---
# ADR 0008 — no event triggers

Raw: `raw/docs/adr/0008-no-event-triggers.md`. Accepted, 2026-09-01.

- Context: the README once promised event triggers because Herdr's manifest supports `[[events]]`. Checked against Herdr 0.8.2 the list is 17 workspace-lifecycle events (worktree, workspace, pane, tab, layout); no git, push, PR or webhook event.
- Decision: no event triggers, not planned.
- Why: building it needs a disk queue plus `SIGUSR1`, a git-root resolver, an `auto/` prefix heuristic to break the self-triggering loop (every run creates a worktree, itself an event), a storm circuit-breaker, and `min_herdr_version` raised to 0.8.2 — all for triggers that cannot express "on push"/"on PR". A hosted relay is the opposite of "the scheduler is a file, not a platform". Alternatives: forge CI, or a polling cron (`gh pr list`, `git fetch`).
- Other things left out: per-automation `env:` (then out of scope: `--env` exists on `workspace create` but not `worktree create`; filed upstream as a request), file-by-file diff viewer, GitHub/Jira/Linear webhooks, mobile approval app, retries / run queue.
- Consequences: README FAQ states it as a decision; `skills/creating-automations/SKILL.md` proposes a polling cron instead. Revisit if Herdr adds a repo-level event.

Note: the `env:` stance is later reversed in [ADR 0015](adr-0015-env-key-and-env-prefix-for-hc.md) (for hc only).
