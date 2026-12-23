# Guide: using the LLM Wiki in an existing project

Back to the [README](../README.md).

## 1. Decide where the wiki lives

- **Inside the repo** (`knowledge/`): the default choice. The wiki is versioned with the code and shows up in PRs.
- **In a separate repo**: better when the knowledge spans several repos, or when the sources contain confidential material that must not end up in the code repo.

## 2. Run the setup

Use [prompts/01-setup.md](../prompts/01-setup.md). If the repo already has an instruction file (`AGENTS.md`, `CLAUDE.md`, ...), the agent only proposes one line to append. The wiki rules stay in `knowledge/AGENTS.md`, separate from the code rules.

## 3. Protect `raw/` (recommended)

A prompt is not a hard boundary: [comments on Karpathy's gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) report agents writing files outside the wiki despite instructions. Do not rely on the prompt alone to keep `raw/` immutable. Use your tool's permission settings if it has them. For example, in Claude Code add this to `.claude/settings.json`:

```json
{ "permissions": { "deny": ["Edit(knowledge/raw/**)", "Write(knowledge/raw/**)"] } }
```

With any tool, review `git diff --stat knowledge/raw` before you commit.

## 4. Bootstrap

Use [prompts/03-bootstrap-existing-project.md](../prompts/03-bootstrap-existing-project.md). You get a first map of the code of at most 15 pages, tied to the SHA of the commit they were verified against. Code is not copied into `raw/`: it is cited by path and commit, so lint can detect when a page goes stale.

## 5. Fill `raw/` with what the code does not say

ADRs, specs, RFCs, postmortems, meeting notes, ticket exports, vendor documentation. For web articles you can use Obsidian Web Clipper. Ingest one source at a time and review the pages the agent proposes to touch.

## 6. Routine

| When | Message |
|---|---|
| A new document arrives | `wiki ingest knowledge/raw/...` |
| You have a question about the project | `wiki query ...` (file useful answers in `syntheses/`) |
| After a release, or once a week | `wiki lint` (flags pages superseded by later commits) |
| After a big refactor or when you inherit the repo | `wiki doctor` (finds docs and code the wiki does not cover yet) |
| You want to see how the pages connect | `wiki diagram` (writes `knowledge/diagram.html`, an interactive map of the pages that opens offline) |
| This repo publishes a new version | paste [prompts/04-update.md](../prompts/04-update.md) with the latest [prompts/01-setup.md](../prompts/01-setup.md) |
| You want agents to file the decisions you make in any task | paste [prompts/06-decision-capture.md](../prompts/06-decision-capture.md) once; then `wiki decisions` shows the pending list |
| You forget a command | `wiki help` (each command, with an example from your repo) |
| Onboarding a colleague | open `knowledge/wiki/index.md`, or the folder in Obsidian (graph view) |

## 7. Caveats

- Review wiki changes like code: one ingest can touch 10–15 pages.
- [Karpathy's gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) reports the pattern working well at moderate scale, around 100 sources. Beyond that, consider [qmd](https://github.com/tobi/qmd) for search.
- Do not put credentials or personal data in `raw/`: everything ends up in the git history.
- The schema evolves: when a convention does not work, ask the agent to update `knowledge/AGENTS.md`.
- You can switch agents at any time: the wiki and the schema are plain markdown.
