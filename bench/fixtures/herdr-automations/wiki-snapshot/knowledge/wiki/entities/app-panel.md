---
type: entity
sources: [codebase-dbb3e7d]
updated: 2026-12-23
code_paths: [app/, internal/api/]
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---

# Desktop-app panel and its JSON contract

- **Panel** (`app/mods/automations/main.js`; `mod.json` is `{ "place": "none" }`): a Herdr app mod (gpui-kit) shown beside Files and Changes. It "never reads or writes automations.yaml or history.jsonl itself": every read and write goes through `herdr-automations … --json`; it only watches the files to know when to ask again ([source](../sources/codebase-dbb3e7d.md), ADR 0011). Agents offered in its form: `claude`, `codex`, `pi`, `copilot`; presets Hourly, Every morning, Weekdays 9:00, Mondays 9:00, Fridays 17:00.
- **Binary lookup:** `herdr-automations` on PATH, else `~/.local/bin/herdr-automations` (Windows: `…\AppData\Local\Programs\herdr-automations\herdr-automations.exe` under the home).
- **Contract** (`internal/api`): `List()` and `History(name, limit)` produce the structs the panel reads; renaming a field breaks the panel. Writes use `put`, `rm`, `seen`, `pause`/`resume` ([CLI](cli-entrypoint.md)).
- The panel shows a banner when no scheduler holds the lock (RECIPE); the scheduler itself runs as the [login service](daemon.md).
- `app/RECIPE.md` is the brief an agent builds the mod from; manual install copies `app/mods/automations` to `~/.config/herdr-app/mods/` (README).

Related: [Backends](../concepts/backends-herdr-and-hc.md), [History](history.md), [Daemon](daemon.md), [CLI](cli-entrypoint.md)
