---
type: concept
sources:
  - codebase-dbb3e7d
  - readme
  - adr-0004-the-host-seam
  - adr-0011-the-app-backend
  - adr-0013-windows-is-community-supported-and-hc-only
  - adr-0015-env-key-and-env-prefix-for-hc
updated: 2026-12-23
code_paths:
  - internal/host
  - internal/hc
  - internal/herdr
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# Host seam and backends

The runner does not spawn Herdr processes itself: it calls Host's provision and do-work methods (ADR 0004), so sequencing and retry logic can be tested. Two backends: the herdr TUI server and herdr-core (`hc`, the desktop app), chosen by `backend` (auto/herdr/hc). Windows is community-supported and hc-only (ADR 0013); `env` applies to hc only (ADR 0015) ([source](../sources/codebase-dbb3e7d.md)). ## Why two hosts

The desktop app runs terminals in herdr-core, has no plugin manifest or startup hook, and shares no agents with the TUI server; a second `host.Host` was added rather than a new seam, with `backend: herdr | hc | auto` (unset = herdr, so old files do not move on upgrade) ([source](../sources/adr-0011-the-app-backend.md)). The panel (JS mod) only talks to the CLI's `--json`; `session:` is refused under hc; `notify` is a no-op there ([source](../sources/adr-0011-the-app-backend.md)).

## Under hc

- Agents must report state to herdr-core: `claude`, `pi`, `copilot` measured, `codex` assumed untested, OpenCode not yet; other kinds are refused at load ([source](../sources/readme.md)).
- hc launches agents without the user's shell setup, hence `env:` ([source](../sources/adr-0015-env-key-and-env-prefix-for-hc.md)).
- `cleanup` is stricter ([cleanup](../entities/cleanup.md)).

## Windows

Community-supported, built and tested by CI, never run by hand by the maintainer; hc is the only backend (missing `backend` and `auto` mean hc, explicit `herdr` is a diagnostic); lock via `LockFileEx`, no `Setsid` ([source](../sources/adr-0013-windows-is-community-supported-and-hc-only.md)). The installer is `scripts/install.ps1`, x64 only ([source](../sources/readme.md)).

See [host](../entities/host.md).
