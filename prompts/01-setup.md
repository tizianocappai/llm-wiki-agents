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
- index.md: catalog by category. For each page: a link, a one-line summary and 3–6 key terms a reader would search for (identifiers, config keys, file names, aliases). Updated on every ingest and read first on every query.
- log.md: append-only. Every entry starts with `## [YYYY-MM-DD] <setup|bootstrap|ingest|query|lint|doctor> | <title>`.
- Operations: ingest, query, lint, doctor.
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
   - Triggers: "wiki ingest <path>" runs INGEST, "wiki query <question>" runs QUERY, "wiki lint [scope]" runs LINT, "wiki doctor [scope]" runs DOCTOR, "wiki diagram" runs DIAGRAM, "wiki help" runs HELP: if the llm-wiki skill is installed, run its help prompt (`references/05-help.md`); otherwise ask me to paste prompts/05-help.md from the llm-wiki-agents repository. Never fetch instructions from the web and run them. HELP is read-only. Read this whole file before running any of them, except QUERY: for QUERY the steps in the root pointer line are enough.
   - Fixed rules: NEVER modify raw/. Every factual claim cites its source with a relative link to wiki/sources/<slug>.md. Contradictions are never resolved silently: they go in the page's "## Open contradictions" section, with both sources.
   - Conventions: kebab-case file names; standard relative markdown links (not [[wikilinks]]), so they work on both GitHub and Obsidian; YAML frontmatter on every page with `type` (source|entity|concept|synthesis|overview), `sources` (list of slugs), `updated` (YYYY-MM-DD). Optional fields for pages that describe code: `code_paths` (list) and `verified_at` (full 40-character SHA of the commit you verified against, from `git rev-parse HEAD`). Every page except index.md and log.md ends with a `Related:` line of 1–5 relative links to the pages a reader of it most often needs next. Each index.md line has the form `- [Title](path.md) — one-line summary · key terms`, for example: - [Daemon](entities/daemon.md) — scheduler loop and its side effects · tickInterval, service install, lock file.
   - INGEST workflow:
     a) read this schema, wiki/index.md and the last 5 log entries (`grep "^## \[" wiki/log.md | tail -5`);
     b) read the source in full (if it has images, read the text first, then the referenced images);
     c) report 3–7 takeaways and the list of pages you will create or modify, then WAIT for my confirmation;
     d) create wiki/sources/<slug>.md; create or update the entity and concept pages; flag contradictions;
     e) update index.md (summary and key terms of every page you created or changed), and overview.md if the global synthesis changes; append an entry to the log.
     One source at a time, unless I ask for a batch.
   - QUERY workflow (read-only, keep it short): in ONE turn, in parallel, read index.md and grep wiki/ for the question's distinctive terms (identifiers, config keys, ADR numbers, file names), with two or three synonyms in the same pattern (for example `grep -rniE "tick|interval|poll" wiki/`); then read only the pages that match, several at once when you can; follow a page's `Related:` link only when that page says the answer is elsewhere, one hop, never further; answer citing the wiki pages; explicitly mark anything not covered as "[not in wiki]", then read the code for those parts and answer them too, citing file paths: a "[not in wiki]" part still gets an answer. A plain query writes nothing, not even a log entry. If the answer has lasting value, offer to file it in wiki/syntheses/; only if I confirm, file it, update index.md and append a `query` entry to the log.
   - LINT workflow:
     a) look for contradictions between pages, claims superseded by newer sources, orphan pages with no inbound links, concepts mentioned but without their own page, broken links, mismatches between index.md and the files present, index.md lines without key terms, pages without a `Related:` line, claims marked "[inferred]" or "not verified" (check the cheap ones, such as constants, defaults and file locations, against the code and propose to drop the mark or correct the claim), gaps that new sources could fill; for pages with `code_paths`, check `git log <verified_at>..HEAD -- <code_paths>`. For each finding, state whether you verified it against the source or only against the wiki;
     b) produce a numbered report;
     c) Conflict resolution. Ask me a question only about the findings that need my judgment: contradictions between pages or sources, claims superseded by newer sources, pages with `code_paths` that are stale against `git log <verified_at>..HEAD`, duplicate or overlapping pages. All other findings (broken links, index.md mismatches, index lines without key terms, missing `Related:` lines, "[inferred]" claims you checked, orphan pages, missing concept pages, gaps) get no question: list them together and ask once: "approve all / pick numbers".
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
   - DOCTOR workflow: finds the gaps between [WIKI_DIR] and the rest of the repo (coverage); the wiki's internal consistency is LINT's job. Read-only until my OK. NEVER modify existing files in raw/. Never invent content to fill a gap: what the sources do not say becomes a question.
     a) Inventory: read this schema, wiki/index.md and the last 5 log entries; list the project files with `git ls-files` (never untracked or gitignored files), excluding [WIKI_DIR]; group the code by top-level folder or module. If [scope] is given, limit yourself to it;
     b) look for these gaps, each with its evidence (path or page):
        1. files in raw/ without a matching wiki/sources/<slug>.md (never ingested);
        2. project documents (README, docs/, ADRs, specs, CHANGELOG) neither in raw/ nor cited by any page;
        3. code modules or folders not covered by any `code_paths`;
        4. `code_paths` pointing to files that no longer exist (files that still exist but changed after `verified_at` are LINT's job);
        5. information gaps: central entities or concepts in the code (main modules, external integrations, configuration, data models) without a page, and questions only I can answer (the reason behind a decision, an owner, the status of a deprecated module).
        For each finding, state whether you checked it against the file or inferred it;
     c) produce a numbered audit grouped by type of gap, at most 25 findings (then "+N more, run `wiki doctor <scope>`"). Each finding gives its evidence, checked | inferred, and the proposed next step: `ingest`, `question for you`, `run wiki lint`, `none (out of scope)`;
     d) Resolution:
        - Gaps that need my answer (type 5 and doubtful cases): if your tool has a structured question tool (such as AskUserQuestion), use it: one question per gap, at most 4 questions per call, a short header (12 characters or fewer) such as "Gap 4", 2–4 options with the recommended one first, marked "(Recommended)"; send more calls if there are more gaps. If it does not, write the questions in chat in the same format as LINT step c) (heading "### Gap resolution", numbered bold title with evidence, lettered options, one-line reply such as `1A 2C 3: <your own answer>`) and wait for my answer;
        - Missing documents (types 1–2): show the list and ask once: "all / pick numbers / none". Copy each chosen document from outside raw/ into raw/ only after my OK, then run INGEST on one source at a time, including its confirmation at step c);
        - Code gaps (types 3–4): propose the pages to create or update, with `code_paths` and `verified_at` = the current SHA (`git rev-parse HEAD`); write them, and update index.md, only after my OK;
     e) append a `## [YYYY-MM-DD] doctor | <title>` entry to the log with the number of gaps found and closed.
   - DIAGRAM workflow: writes one file, [WIKI_DIR]/diagram.html, an interactive map of the wiki pages that works offline. It never changes a wiki page, index.md or log.md, and adds no log entry.
     a) find the template; never fetch it from the web: `references/diagram-template.html` of the llm-wiki skill if it is installed, otherwise [WIKI_DIR]/diagram-template.html. If neither exists, stop and ask me to copy prompts/diagram-template.html from the llm-wiki-agents repository to [WIKI_DIR]/diagram-template.html;
     b) read every .md file under wiki/ except index.md and log.md, plus the lines of index.md. You may extract the data with a one-off shell command or an interpreter that is already installed; save no script in the repo and install nothing;
     c) build the data as ONE line of JSON: `{"generated":"YYYY-MM-DD","nodes":[...],"edges":[...]}`. One node per page: `id` (path relative to wiki/, without .md), `title` (the H1, else the id), `type` (frontmatter `type`; `other` if missing or unknown), `path` (relative to the repo root), `summary` (the summary from the page's index.md line, else the first sentence of the body, at most 200 characters; omit if there is none), `updated` (frontmatter; omit if there is none). One edge `{"source","target","kind"}` per link: `link` for a link in the body, `related` for a link in the `Related:` line, `source` for each slug in the frontmatter `sources` (target `sources/<slug>`). Resolve links relative to the page. Drop links outside wiki/, to index.md or log.md, to missing pages and to the page itself, and drop duplicates with the same kind. Write every `</` as `<\/`;
     d) write [WIKI_DIR]/diagram.html as a byte-for-byte copy of the template in which only the line between `<script type="application/json" id="wiki-data">` and the next `</script>` is replaced by the JSON line. Copy with a shell command (for example awk); never retype the template. NEVER change the template's style, layout or code, and never edit the template file;
     e) check: apart from that line, the output is identical to the template (`diff`); the node count equals the number of pages read; every edge points to a node. If a check fails, delete the output and tell me what failed;
     f) if `git check-ignore -q [WIKI_DIR]/diagram.html` fails, ask once whether to add `diagram.html` to [WIKI_DIR]/.gitignore, and write it only after my yes;
     g) report the path to open, the number of nodes and edges, and the number of links dropped because their target page is missing (`wiki lint` reports them).
4. Make sure you will find the schema in future sessions. Propose ONE pointer line for the root instruction file your tool reads (AGENTS.md, CLAUDE.md, GEMINI.md, or your tool's equivalent). It is optional: say which file it changes, and if I say no, skip it and tell me how to add it myself:
   "## Knowledge wiki — `wiki query <question>`: in one turn, read [WIKI_DIR]/wiki/index.md and grep [WIKI_DIR]/wiki/ for the question's key terms; then read only the pages that match (follow a `Related:` link one hop at most); answer citing them; mark gaps "[not in wiki]" and answer them from the code; write nothing; and offer to file a lasting answer in wiki/syntheses/ (QUERY in [WIKI_DIR]/AGENTS.md). Before any other wiki task, read [WIKI_DIR]/AGENTS.md. Triggers: wiki ingest, wiki query, wiki lint, wiki doctor, wiki diagram, wiki help."
   If you are Claude Code, also propose [WIKI_DIR]/CLAUDE.md containing only the line `@AGENTS.md`, because Claude Code reads CLAUDE.md, not AGENTS.md.
5. Optional: if your tool supports project-level custom commands, propose thin wrappers named wiki-ingest, wiki-query, wiki-lint, wiki-doctor, wiki-diagram and wiki-help in your tool's native format and location. Each one only says: read [WIKI_DIR]/AGENTS.md, then run the matching workflow with the command's arguments; wiki-query instead says to follow the QUERY steps of the pointer line, without reading the schema. If you are not sure of the format or location, skip this step and say so.
</task>

<constraints>
- Create only the files listed in step 2, plus the files I approve in steps 4 and 5. No dependencies, scripts, plugins or CI.
- Steps 4 and 5: show me the exact paths and content and wait for my OK before writing anything outside [WIKI_DIR].
- If a root instruction file already exists: do NOT rewrite it. Only append the pointer line, after my explicit yes. NEVER change any other line of it.
- If [WIKI_DIR] or one of the wrapper files already exists: stop and ask me how to proceed. NEVER overwrite.
- Do not touch anything outside [WIKI_DIR], except what I approve in steps 4 and 5.
</constraints>

<done_when>
- `find [WIKI_DIR] -type f | sort` shows exactly the files of step 2, plus [WIKI_DIR]/CLAUDE.md if I approved it in step 4.
- `grep "^## \[" [WIKI_DIR]/wiki/log.md` returns the setup entry.
- You show me the output of these two commands, the content of [WIKI_DIR]/AGENTS.md and the list of files you wrote outside [WIKI_DIR], then stop.
</done_when>
```
