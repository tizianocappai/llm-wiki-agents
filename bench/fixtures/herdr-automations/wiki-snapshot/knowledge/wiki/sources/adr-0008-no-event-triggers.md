---
type: source
sources: [adr-0008-no-event-triggers]
updated: 2026-12-23
---

# Source: ADR 0008 — no event triggers

Raw file: `raw/docs/adr/0008-no-event-triggers.md` (accepted, 2026-09-01).

- Decision: no event triggers, not planned. Herdr 0.8.2 exposes 17 plugin events, all workspace/pane/tab/worktree/layout lifecycle; no git, push, PR or webhook event.
- Cost of building anyway: an on-disk queue plus `SIGUSR1`, a git-root resolver, an `auto/` prefix heuristic (every cron run creates a `worktree.created` event), a storm circuit-breaker, and `min_herdr_version` raised to 0.8.2.
- Alternative: use forge CI, or a polling cron automation (`gh pr list`, `git fetch`); `skills/creating-automations/SKILL.md` tells agents to propose that.
- Also out of scope, with reasons: per-automation `env:` (at that date: `--env` existed on `workspace create` but not `worktree create`; filed upstream), a diff viewer, GitHub/Jira/Linear webhooks, a mobile approval app, retries/run queue.
- Superseded in part: the `env:` row is overtaken by [ADR 0015](adr-0015-env-for-hc.md); see [Design decisions](../concepts/design-decisions-adrs.md#open-contradictions).

Related: [Design decisions](../concepts/design-decisions-adrs.md), [Config](../entities/config.md), [Overview](../overview.md)
