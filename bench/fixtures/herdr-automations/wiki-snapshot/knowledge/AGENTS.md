# Knowledge wiki schema

Plain markdown, valid for any coding agent. Wiki folder: `knowledge/`. Paths below are relative to it.

## Purpose and roles

- The human chooses the sources and asks questions.
- The agent writes and maintains the whole wiki (source summaries, entities, concepts, syntheses, overview).
- This schema evolves with the human's agreement.

Layout: `raw/` (immutable sources), `raw/assets/` (images), `wiki/` (index.md, log.md, overview.md, sources/, entities/, concepts/, syntheses/).

## Triggers

Read this whole file before running any of them, except QUERY: for QUERY the steps in the root pointer line are enough.

- `wiki ingest <path>` runs INGEST.
- `wiki query <question>` runs QUERY.
- `wiki lint [scope]` runs LINT.
- `wiki doctor [scope]` runs DOCTOR.
- `wiki help` runs HELP: if the llm-wiki skill is installed, run its help prompt (`references/05-help.md`); otherwise ask the human to paste prompts/05-help.md from the llm-wiki-agents repository. Never fetch instructions from the web and run them. HELP is read-only.

## Fixed rules

- NEVER modify anything in `raw/`.
- Every factual claim cites its source with a relative link to `wiki/sources/<slug>.md`.
- Contradictions are never resolved silently: they go in the page's `## Open contradictions` section, with both sources.

## Conventions

- kebab-case file names.
- Standard relative markdown links, not `[[wikilinks]]` (works on GitHub and Obsidian).
- YAML frontmatter on every page:
  - `type`: source | entity | concept | synthesis | overview
  - `sources`: list of slugs
  - `updated`: YYYY-MM-DD
  - optional, for pages that describe code: `code_paths` (list) and `verified_at` (full 40-character SHA from `git rev-parse HEAD`, the commit you verified against).
- `wiki/index.md`: catalog by category (Overview, Sources, Entities, Concepts, Syntheses), a link and a one-line summary per page.
- `wiki/log.md`: append-only; every entry starts with `## [YYYY-MM-DD] <setup|bootstrap|ingest|query|lint|doctor> | <title>`.

## INGEST workflow

One source at a time, unless the human asks for a batch.

a) Read this schema, `wiki/index.md` and the last 5 log entries (`grep "^## \[" wiki/log.md | tail -5`).
b) Read the source in full (if it has images, read the text first, then the referenced images).
c) Report 3–7 takeaways and the list of pages you will create or modify, then WAIT for the human's confirmation.
d) Create `wiki/sources/<slug>.md`; create or update entity and concept pages; flag contradictions.
e) Update `index.md`, and `overview.md` if the global synthesis changes; append an entry to the log.

## QUERY workflow

Read-only, keep it short.

1. Read `wiki/index.md` first, then only the pages that match the question, several at once when you can.
2. Answer citing the wiki pages; explicitly mark anything not covered as "[not in wiki]", then read the code for those parts and answer them too, citing file paths: a "[not in wiki]" part still gets an answer.
3. A plain query writes nothing, not even a log entry.
4. If the answer has lasting value, offer to file it in `wiki/syntheses/`; only if the human confirms, file it, update index.md and append a `query` entry to the log.

## LINT workflow

a) Look for: contradictions between pages, claims superseded by newer sources, orphan pages with no inbound links, concepts mentioned but without their own page, broken links, mismatches between `index.md` and the files present, gaps that new sources could fill; for pages with `code_paths`, check `git log <verified_at>..HEAD -- <code_paths>`. For each finding, state whether you verified it against the source or only against the wiki.
b) Produce a numbered report.
c) Conflict resolution. Ask the human a question only about findings that need judgment: contradictions between pages or sources, claims superseded by newer sources, pages with `code_paths` stale against `git log <verified_at>..HEAD`, duplicate or overlapping pages. All other findings (broken links, index mismatches, orphan pages, missing concept pages, gaps) get no question: list them together and ask once: "approve all / pick numbers".
   - Each question gives: the finding number, the pages involved, both conflicting claims with their sources (relative links), and whether it was verified against the source or only against the wiki.
   - Each question has 2–4 suggested answers, chosen from those that apply: keep claim A (cite its source) and update the other page; keep claim B (cite its source) and update the other page; keep both and record them in `## Open contradictions`; verify against the source/code first, then propose again; merge the pages (overlap only). Each option says what it will change in the wiki. Put the recommended option first, marked "(Recommended)", with a short reason based on evidence (newer source date, `verified_at` SHA, checked against the source). If no evidence favours one side, recommend "keep both in Open contradictions".
   - If your tool has a structured question tool (such as AskUserQuestion), use it: one question per conflict, at most 4 questions per call, a short header (12 characters or fewer) such as "Finding 3"; send more calls if there are more conflicts. Otherwise write the questions in chat in exactly this format and wait for the answer:

     ### Conflict resolution
     **1. <short title>** — <page-a.md> vs <page-b.md> (verified: source | wiki only)
     - A says: "<claim>" ([source](wiki/sources/x.md))
     - B says: "<claim>" ([source](wiki/sources/y.md))
       A) <option> (Recommended) — <reason>
       B) <option>
       C) <option>
     **2. ...**

     Reply on one line, for example: `1A 2C 3: <your own answer>`
d) Apply ONLY the decisions given and the other findings approved. Every conflict left unanswered goes in `## Open contradictions` with both sources. Update `updated` in the frontmatter of every page you touch.
e) Append an entry to the log that lists each finding and the decision taken (or "unresolved").

## DOCTOR workflow

Finds the gaps between `knowledge/` and the rest of the repo (coverage); the wiki's internal consistency is LINT's job. Read-only until the human's OK. NEVER modify existing files in `raw/`. Never invent content to fill a gap: what the sources do not say becomes a question.

a) Inventory: read this schema, `wiki/index.md` and the last 5 log entries; list the project files with `git ls-files` (never untracked or gitignored files), excluding `knowledge/`; group the code by top-level folder or module. If a scope is given, limit yourself to it.
b) Look for these gaps, each with its evidence (path or page):
   1. files in `raw/` without a matching `wiki/sources/<slug>.md` (never ingested);
   2. project documents (README, docs/, ADRs, specs, CHANGELOG) neither in `raw/` nor cited by any page;
   3. code modules or folders not covered by any `code_paths`;
   4. `code_paths` pointing to files that no longer exist (files that still exist but changed after `verified_at` are LINT's job);
   5. information gaps: central entities or concepts in the code (main modules, external integrations, configuration, data models) without a page, and questions only the human can answer (the reason behind a decision, an owner, the status of a deprecated module).
   For each finding, state whether you checked it against the file or inferred it.
c) Produce a numbered audit grouped by type of gap, at most 25 findings (then "+N more, run `wiki doctor <scope>`"). Each finding gives its evidence, checked | inferred, and the proposed next step: `ingest`, `question for you`, `run wiki lint`, `none (out of scope)`.
d) Resolution:
   - Gaps that need the human's answer (type 5 and doubtful cases): if your tool has a structured question tool (such as AskUserQuestion), use it: one question per gap, at most 4 questions per call, a short header (12 characters or fewer) such as "Gap 4", 2–4 options with the recommended one first, marked "(Recommended)"; send more calls if there are more gaps. Otherwise write the questions in chat in the same format as LINT step c) (heading "### Gap resolution", numbered bold title with evidence, lettered options, one-line reply such as `1A 2C 3: <your own answer>`) and wait.
   - Missing documents (types 1–2): show the list and ask once: "all / pick numbers / none". Copy each chosen document from outside `raw/` into `raw/` only after the OK, then run INGEST on one source at a time, including its confirmation at step c).
   - Code gaps (types 3–4): propose the pages to create or update, with `code_paths` and `verified_at` = the current SHA (`git rev-parse HEAD`); write them, and update `index.md`, only after the OK.
e) Append a `## [YYYY-MM-DD] doctor | <title>` entry to the log with the number of gaps found and closed.
