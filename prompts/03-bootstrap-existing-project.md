# Prompt 3 — Bootstrap an existing project

Run this after [setup](01-setup.md). It creates a first map of the code in the wiki, tied to the SHA of the commit it was verified against.

```
<context>
The wiki in [WIKI_DIR] has just been created and the schema is in [WIKI_DIR]/AGENTS.md: read it first and follow its conventions.
This repository already contains code and documentation. I want a first map of the project inside the wiki.
</context>

<task>
1. Run `git rev-parse HEAD` and use the resulting SHA as `verified_at`.
2. READ-ONLY, explore the repo structure (top-level folders, entry points, dependency manifests, README, docs/ and existing ADRs).
3. Propose at most 15 pages to create or update: the existing overview.md (update it, do not recreate it), entity pages for the main modules or services, concept pages for domain concepts and architectural patterns. For each one give title, type and code_paths. Then WAIT for my confirmation.
4. After confirmation, create or update the pages with `code_paths` and `verified_at` in the frontmatter, each ending with a `Related:` line as the schema says. Also create wiki/sources/codebase-<first-7-chars-of-sha>.md as the reference source: code is not copied into raw/.
5. List the existing documents (README, docs/, ADRs, specs) worth copying into raw/ for later ingests. Do not copy them yourself.
6. Update index.md (summary and key terms for each page, as the schema says) and append a `## [YYYY-MM-DD] bootstrap | First code map at <first-7-chars-of-sha>` entry to log.md.
</task>

<constraints>
- NEVER modify files outside [WIKI_DIR]. Code is read-only.
- Describe only what you read in the code. Before you mark a claim "[inferred]", check it if it is cheap to check: constants, defaults, config keys and file locations need one read or one grep. Mark "[inferred]" only what you still could not verify, so that a later query does not have to go back to the code for it.
- Stop after step 6 with a summary: pages created, uncertain points, recommended next ingests.
</constraints>
```
