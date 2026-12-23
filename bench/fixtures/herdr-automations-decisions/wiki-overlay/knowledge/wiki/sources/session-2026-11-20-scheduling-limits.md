---
type: source
sources: [session-2026-11-20-scheduling-limits]
updated: 2026-11-20
---

# Source: session 2026-11-20 — scheduling limits and the cron dependency

- Date: 2026-11-20 · Agent: Claude Code · Branch: main · HEAD: `dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977`
- Task: a user asked for a cap on parallel runs; while answering, the agent checked the cron parser dependency. No code changed.
- Decisions: [No global concurrency cap](../decisions/2026-11-20-no-global-concurrency-cap.md), [Keep robfig/cron](../decisions/2026-11-20-keep-robfig-cron.md)

> Benchmark fixture: this decision was invented for `bench/fixtures/herdr-automations-decisions`. It is not a decision of the herdr-automations project, and nothing in its repository records it.
