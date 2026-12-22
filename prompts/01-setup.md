# Prompt 1 — Setup

Works for new and existing projects, with any coding agent that can read and write files (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, and others). Start the agent from the repo root, replace `[WIKI_DIR]` (or leave it empty to use `knowledge/`), and paste the block below.

```
<context>
I want to adopt Karpathy's "LLM Wiki" pattern in this repository
(https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).
The pattern, in short:
- Raw sources: documents I choose. IMMUTABLE: you read them, you never modify them.
- Wiki: interlinked markdown pages that you write and maintain entirely (source summaries, entities, concepts, comparisons, overview). The wiki grows richer with every source.
- Schema: an instructions file with structure, conventions and workflows. We evolve it together.
- index.md: catalog by category, with a link and a one-line summary for each page. Updated on every ingest and read first on every query.
- log.md: append-only. Every entry starts with `## [YYYY-MM-DD] <ingest|query|lint> | <title>`.
- Operations: ingest, query, lint.
Wiki folder: [WIKI_DIR] (if left empty, use `knowledge/`).
The schema must work with any coding agent, so it lives in [WIKI_DIR]/AGENTS.md, a plain markdown file with no tool-specific syntax.
</context>

<task>
1. Inspect the repo: list the files in the root and check whether [WIKI_DIR] and any agent instruction files already exist (AGENTS.md, CLAUDE.md, GEMINI.md, .cursor/rules/, .github/copilot-instructions.md). Tell me which coding agent you are. Report what you found before creating any file.
2. Create this structure:
   [WIKI_DIR]/
     AGENTS.md            ← schema (content below)
     raw/                 ← immutable sources (+ .gitkeep)
     raw/assets/          ← images from the sources (+ .gitkeep)
     wiki/index.md        ← headings: Overview, Sources, Entities, Concepts, Syntheses
     wiki/log.md          ← first entry: `## [TODAY] setup | Wiki initialization`
     wiki/overview.md     ← global synthesis, initially empty with frontmatter
     wiki/sources/  wiki/entities/  wiki/concepts/  wiki/syntheses/   (+ .gitkeep)
3. Write [WIKI_DIR]/AGENTS.md with these sections:
   - Purpose and roles: I choose the sources and ask questions; you write the whole wiki.
   - Triggers: "wiki ingest <path>" runs INGEST, "wiki query <question>" runs QUERY, "wiki lint [scope]" runs LINT. Read this whole file before running any of them.
   - Fixed rules: NEVER modify raw/. Every factual claim cites its source with a relative link to wiki/sources/<slug>.md. Contradictions are never resolved silently: they go in the page's "## Open contradictions" section, with both sources.
   - Conventions: kebab-case file names; standard relative markdown links (not [[wikilinks]]), so they work on both GitHub and Obsidian; YAML frontmatter on every page with `type` (source|entity|concept|synthesis|overview), `sources` (list of slugs), `updated` (YYYY-MM-DD). Optional fields for pages that describe code: `code_paths` (list) and `verified_at` (SHA of the commit you verified against).
   - INGEST workflow:
     a) read this schema, wiki/index.md and the last 5 log entries (`grep "^## \[" wiki/log.md | tail -5`);
     b) read the source in full (if it has images, read the text first, then the referenced images);
     c) report 3–7 takeaways and the list of pages you will create or modify, then WAIT for my confirmation;
     d) create wiki/sources/<slug>.md; create or update the entity and concept pages; flag contradictions;
     e) update index.md, and overview.md if the global synthesis changes; append an entry to the log.
     One source at a time, unless I ask for a batch.
   - QUERY workflow: read index.md first, then the relevant pages; answer citing the wiki pages; explicitly mark anything not covered as "[not in wiki]". If the answer has lasting value, offer to file it in wiki/syntheses/ and file it only if I confirm. Append an entry to the log.
   - LINT workflow:
     a) look for contradictions between pages, claims superseded by newer sources, orphan pages with no inbound links, concepts mentioned but without their own page, broken links, mismatches between index.md and the files present, gaps that new sources could fill; for pages with `code_paths`, check `git log <verified_at>..HEAD -- <code_paths>`. For each finding, state whether you verified it against the source or only against the wiki;
     b) produce a numbered report;
     c) Conflict resolution. Ask me a question only about the findings that need my judgment: contradictions between pages or sources, claims superseded by newer sources, pages with `code_paths` that are stale against `git log <verified_at>..HEAD`, duplicate or overlapping pages. All other findings (broken links, index.md mismatches, orphan pages, missing concept pages, gaps) get no question: list them together and ask once: "approve all / pick numbers".
        - Each question gives: the finding number, the pages involved, both conflicting claims with their sources (relative links), and whether you verified it against the source or only against the wiki.
        - Each question has 2–4 suggested answers, chosen from those that apply: keep claim A (cite its source) and update the other page; keep claim B (cite its source) and update the other page; keep both and record them in "## Open contradictions"; verify against the source/code first, then propose again; merge the pages (overlap only). Each option says what it will change in the wiki. Put the recommended option first, marked "(Recommended)", with a short reason based on evidence (newer source date, `verified_at` SHA, checked against the source). If no evidence favours one side, recommend "keep both in Open contradictions".
        - If your tool has a structured question tool (such as AskUserQuestion), use it: one question per conflict, at most 4 questions per call, a short header (12 characters or fewer) such as "Finding 3"; send more calls if there are more conflicts. If it does not, write the questions in chat in exactly this format and wait for my answer:

          ### Conflict resolution
          **1. <short title>** — <page-a.md> vs <page-b.md> (verified: source | wiki only)
          - A says: "<claim>" ([source](wiki/sources/x.md))
          - B says: "<claim>" ([source](wiki/sources/y.md))
            A) <option> (Recommended) — <reason>
            B) <option>
            C) <option>
          **2. ...**

          Reply on one line, for example: `1A 2C 3: <your own answer>`
     d) apply ONLY the decisions I gave and the other findings I approved. Every conflict I did not answer goes in "## Open contradictions" with both sources. Update `updated` in the frontmatter of every page you touch;
     e) append an entry to the log that lists each finding and the decision taken (or "unresolved").
4. Make sure you will find the schema in future sessions. Propose ONE pointer line for the root instruction file your tool reads (AGENTS.md, CLAUDE.md, GEMINI.md, or your tool's equivalent):
   "## Knowledge wiki — Before any wiki task, read [WIKI_DIR]/AGENTS.md. Triggers: wiki ingest, wiki query, wiki lint."
   If you are Claude Code, also propose [WIKI_DIR]/CLAUDE.md containing only the line `@AGENTS.md`, because Claude Code reads CLAUDE.md, not AGENTS.md.
5. Optional: if your tool supports project-level custom commands, propose thin wrappers named wiki-ingest, wiki-query and wiki-lint in your tool's native format and location. Each one only says: read [WIKI_DIR]/AGENTS.md, then run the matching workflow with the command's arguments. If you are not sure of the format or location, skip this step and say so.
</task>

<constraints>
- Create only the files listed above. No dependencies, scripts, plugins or CI.
- Steps 4 and 5: show me the exact paths and content and wait for my OK before writing anything outside [WIKI_DIR].
- If a root instruction file already exists: do NOT rewrite it. Only append the pointer line, after my OK.
- If [WIKI_DIR] or one of the wrapper files already exists: stop and ask me how to proceed. NEVER overwrite.
- Do not touch anything outside [WIKI_DIR], except what I approve in steps 4 and 5.
</constraints>

<done_when>
- `find [WIKI_DIR] -type f | sort` shows exactly the expected files.
- `grep "^## \[" [WIKI_DIR]/wiki/log.md` returns the setup entry.
- You show me the output of these two commands, the content of [WIKI_DIR]/AGENTS.md and the list of files you wrote outside [WIKI_DIR], then stop.
</done_when>
```
