
## Decisions

- [Rotate history.jsonl by size](decisions/2026-11-12-history-rotation.md) — 10 MB, three files, v0.17 · history.jsonl, rotation, SQLite, retention
- [No telemetry](decisions/2026-11-12-no-telemetry.md) — nothing leaves the machine · telemetry, PostHog, privacy, --json
- [No global concurrency cap](decisions/2026-11-20-no-global-concurrency-cap.md) — stagger cron lines instead · max_parallel, parallel runs, overlap, stagger
- [Keep robfig/cron/v3](decisions/2026-11-20-keep-robfig-cron.md) — fork rather than switch · robfig/cron, gronx, parser, dependency
- [v1.0 criteria](decisions/2026-12-02-v1-criteria.md) — schema frozen, hc CI, no P1 · v1.0, release, schema, stability
- [Tick stays at 30 s](decisions/2026-12-02-tick-stays-30s.md) — 10 s costs battery · tickInterval, 10 s, battery, seconds field
- [One automations.yaml, no include](decisions/2026-12-09-one-config-file.md) — no include: key, no conf.d · include, conf.d, split config, per-repo files

## Sessions

- [Session 2026-11-12 — history and privacy](sources/session-2026-11-12-history-and-privacy.md) — history growth, telemetry · session
- [Session 2026-11-20 — scheduling limits](sources/session-2026-11-20-scheduling-limits.md) — parallel cap, cron dependency · session
- [Session 2026-12-02 — release and tick](sources/session-2026-12-02-release-and-tick.md) — v1.0, tick interval · session
- [Session 2026-12-09 — splitting automations.yaml](sources/session-2026-12-09-config-split.md) — one file per repo request · session
