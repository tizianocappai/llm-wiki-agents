---
type: concept
sources:
  - adr-0008-no-event-triggers
  - adr-0006-occurrences-are-dropped-not-queued
  - adr-0003-model-names-are-not-validated
  - adr-0015-env-key-and-env-prefix-for-hc
  - readme
updated: 2026-12-23
---
# Scope boundaries: what the plugin refuses to be

"An automation is one prompt on a clock" ([source](../sources/readme.md)). Consequences recorded as decisions:

- **No event triggers.** Herdr 0.8.2 exposes 17 workspace-lifecycle events and no git, push, PR or webhook event; building triggers would need a queue, a resolver, a loop breaker and a storm breaker. Use forge CI, or a polling cron ([source](../sources/adr-0008-no-event-triggers.md)).
- **No queue, no retries.** Overlapping occurrences are dropped and recorded `skipped`; same-minute automations all run ([source](../sources/adr-0006-occurrences-are-dropped-not-queued.md)).
- **No webhooks, relay, mobile approval, diff viewer** ([source](../sources/adr-0008-no-event-triggers.md)).
- **No hidden behaviour**: no staggering, no reaping, no throttling; where behaviour could surprise (overlap, accumulating worktrees) it reports and waits ([source](../sources/readme.md)).
- **Model names are not validated**, only whether the agent kind accepts `--model` ([source](../sources/adr-0003-model-names-are-not-validated.md)).
- **Multi-step chores** go into a herdr-workflows workflow (`workflow:`) ([source](../sources/readme.md)).

## Open contradictions

- ADR 0008 lists per-automation `env:` as out of scope ([source](../sources/adr-0008-no-event-triggers.md)); ADR 0015 (2026-12-09) adds `env:` for `backend: hc` ([source](../sources/adr-0015-env-key-and-env-prefix-for-hc.md)). Likely a later narrowing, since the ADR 0008 blocker concerned `worktree create` under herdr; the later ADR does not mention ADR 0008.
- The README says "no daemon to install" ([source](../sources/readme.md)), yet the same README and ADR 0011 describe `service install` for app users ([source](../sources/adr-0011-the-app-backend.md)). Probably "no daemon to install" refers to the TUI plugin only; not verified.
