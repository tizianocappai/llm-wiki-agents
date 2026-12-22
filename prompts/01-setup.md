# Prompt 1 — Setup

Works for new and existing projects. Start Claude Code from the repo root, replace `[WIKI_DIR]` (or leave it empty to use `knowledge/`), and paste the block below.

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
</context>

<task>
1. Inspect the repo: list the files in the root and check whether CLAUDE.md, .claude/commands/ and [WIKI_DIR] already exist. Report what you found before creating any file.
2. Create this structure:
   [WIKI_DIR]/
     CLAUDE.md            ← schema (content below)
     raw/                 ← immutable sources (+ .gitkeep)
     raw/assets/          ← images from the sources (+ .gitkeep)
     wiki/index.md        ← headings: Overview, Sources, Entities, Concepts, Syntheses
     wiki/log.md          ← first entry: `## [TODAY] setup | Wiki initialization`
     wiki/overview.md     ← global synthesis, initially empty with frontmatter
     wiki/sources/  wiki/entities/  wiki/concepts/  wiki/syntheses/   (+ .gitkeep)
   .claude/commands/wiki-ingest.md, wiki-query.md, wiki-lint.md
3. Write [WIKI_DIR]/CLAUDE.md with these sections:
   - Purpose and roles: I choose the sources and ask questions; you write the whole wiki.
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
   - LINT workflow: look for contradictions between pages, claims superseded by newer sources, orphan pages with no inbound links, concepts mentioned but without their own page, broken links, mismatches between index.md and the files present, gaps that new sources could fill; for pages with `code_paths`, check `git log <verified_at>..HEAD -- <code_paths>`. For each finding, state whether you verified it against the source or only against the wiki. Produce a numbered report and fix ONLY the items I approve. Append an entry to the log.
4. Each file in .claude/commands/ makes Claude read [WIKI_DIR]/CLAUDE.md and then run the matching workflow using $ARGUMENTS (ingest: path of the source; query: the question; lint: optional scope).
</task>

<constraints>
- Create only the files listed above. No dependencies, scripts, plugins or CI.
- If a CLAUDE.md already exists in the root: do NOT rewrite it. Propose appending only this section at the end and wait for my OK before modifying it:
  "## Knowledge wiki — See [WIKI_DIR]/CLAUDE.md. Use /wiki-ingest, /wiki-query, /wiki-lint."
- If [WIKI_DIR] or one of the commands already exists: stop and ask me how to proceed. NEVER overwrite.
- Do not touch anything outside [WIKI_DIR] and .claude/commands/.
</constraints>

<done_when>
- `find [WIKI_DIR] .claude/commands -type f | sort` shows exactly the expected files.
- `grep "^## \[" [WIKI_DIR]/wiki/log.md` returns the setup entry.
- You show me the output of these two commands and the content of [WIKI_DIR]/CLAUDE.md, then stop.
</done_when>
```
