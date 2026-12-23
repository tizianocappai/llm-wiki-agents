---
type: entity
sources:
  - codebase-dbb3e7d
updated: 2026-12-23
code_paths:
  - internal/pane
  - app
verified_at: dbb3e7d6d0d9e94f698eaf458285db2e1b0f0977
---
# pane and app panel

`internal/pane`: the Herdr overlay pane "board", a live list of automations with schedule and last run, plus one-key run-now (Bubble Tea and lipgloss are in `go.mod`) ([source](../sources/codebase-dbb3e7d.md)).

`app/mods/automations` (`main.js`, `mod.json`): a JavaScript mod for the Herdr desktop app. It only talks to the CLI (ADR 0011); install notes are in `app/RECIPE.md`. The mod's internals were not read.
