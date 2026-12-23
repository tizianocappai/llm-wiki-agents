---
type: entity
sources:
  - codebase-dbb3e7d
updated: 2026-12-23
code_paths:
  - internal/schedule
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# schedule

Pure decision logic: `Plan(cfg, state, now)` returns what should happen now as values (fire, missed, register); it fires nothing, writes no history and touches no files. Also `NextRun`, `Collisions` and `CollidesWith` (cron overlap checks) ([source](../sources/codebase-dbb3e7d.md)). Uses `robfig/cron/v3`.

See [wall-clock scheduling](../concepts/wall-clock-scheduling.md). Consumed by [daemon](daemon.md).
