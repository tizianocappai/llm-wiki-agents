# LLM Wiki for Claude Code

Ready-to-paste Claude Code prompts for adopting Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern. Instead of running RAG on every question, the agent builds and maintains a markdown wiki of interlinked pages over time.

The pattern has three layers:

- **`raw/`**: the sources you choose. They are immutable.
- **`wiki/`**: the pages written and maintained by the LLM, with `index.md` (catalog) and `log.md` (append-only history).
- **Schema** (`CLAUDE.md`): structure, conventions and workflows.

There are three operations: **ingest**, **query** and **lint**.

The gist is intentionally abstract. Folder names, frontmatter, link format and slash commands are choices made by this repo.

## Prompts

| File | When |
|---|---|
| [prompts/01-setup.md](prompts/01-setup.md) | Once, to create the structure, schema and slash commands |
| [prompts/02-daily-use.md](prompts/02-daily-use.md) | Every day: `/wiki-ingest`, `/wiki-query`, `/wiki-lint` |
| [prompts/03-bootstrap-existing-project.md](prompts/03-bootstrap-existing-project.md) | Once, in a repo that already has code |

> These prompts are for an agent with real system access. Before pasting them, review the file scope limits, forbidden actions and stop conditions, and check that paths and permissions match your project.

## Structure created by the setup

```
knowledge/
  CLAUDE.md          schema
  raw/               immutable sources
  raw/assets/        images from the sources
  wiki/
    index.md
    log.md
    overview.md
    sources/  entities/  concepts/  syntheses/
.claude/commands/
  wiki-ingest.md  wiki-query.md  wiki-lint.md
```

## Guide: using it in an existing project

### 1. Decide where the wiki lives

- **Inside the repo** (`knowledge/`): the default choice. The wiki is versioned with the code and shows up in PRs.
- **In a separate repo**: better when the knowledge spans several repos, or when the sources contain confidential material that must not end up in the code repo.

### 2. Run the setup

Use [prompts/01-setup.md](prompts/01-setup.md). If the repo already has a `CLAUDE.md`, the agent only proposes a 2-line section to append. The wiki rules stay in `knowledge/CLAUDE.md`, separate from the code rules.

### 3. Protect `raw/` with permissions (recommended)

Comments on the gist show that a prompt alone is not enough to stop the agent from modifying the sources. Add this to `.claude/settings.json`:

```json
{ "permissions": { "deny": ["Edit(knowledge/raw/**)", "Write(knowledge/raw/**)"] } }
```

### 4. Bootstrap

Use [prompts/03-bootstrap-existing-project.md](prompts/03-bootstrap-existing-project.md). You get a first map of the code of at most 15 pages, tied to the SHA of the commit they were verified against. Code is not copied into `raw/`: it is cited by path and commit, so lint can detect when a page goes stale.

### 5. Fill `raw/` with what the code does not say

ADRs, specs, RFCs, postmortems, meeting notes, ticket exports, vendor documentation. For web articles you can use Obsidian Web Clipper. Ingest one source at a time and review the pages the agent proposes to touch.

### 6. Routine

| When | Command |
|---|---|
| A new document arrives | `/wiki-ingest knowledge/raw/...` |
| You have a question about the project | `/wiki-query ...` (file useful answers in `syntheses/`) |
| After a release, or once a week | `/wiki-lint` (flags pages superseded by later commits) |
| Onboarding a colleague | open `knowledge/wiki/index.md`, or the folder in Obsidian (graph view) |

### 7. Caveats

- Review wiki changes like code: one ingest can touch 10–15 pages.
- Up to roughly 100 sources, `index.md` is enough. Beyond that, consider [qmd](https://github.com/tobi/qmd) for search.
- Do not put credentials or personal data in `raw/`: everything ends up in the git history.
- The schema evolves: when a convention does not work, ask the agent to update `knowledge/CLAUDE.md`.

## License

[MIT](LICENSE)
