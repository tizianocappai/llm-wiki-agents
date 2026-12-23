# Prompt 5 — Help

Shows what the LLM Wiki can do: each command, when to use it, what it produces, and an example ready to copy. The examples use real files from your repo when there are any. It is read-only: it creates and changes no files. Start the agent from the repo root, replace `[WIKI_DIR]` (or leave it empty to use `knowledge/`), and paste the block below, or type `wiki help`.

```
<context>
I use the LLM Wiki prompts from https://github.com/tizianocappai/llm-wiki-agents.
I want a short help: what each command does, and an example I can copy.
Wiki folder: [WIKI_DIR] (if left empty, use `knowledge/`).
This task is READ-ONLY.
</context>

<task>
1. Find the state of the repo. Check in this order and use the first one that matches:
   - A. Wiki present: [WIKI_DIR]/AGENTS.md exists.
   - B. Project without a wiki: `git ls-files` lists code or documentation (README, docs/, source folders).
   - C. Empty repo: no commits, or only files such as .gitignore and LICENSE.
   Tell me the state in one line.
2. Collect the data for the examples:
   - A: read [WIKI_DIR]/AGENTS.md, [WIKI_DIR]/wiki/index.md and the last 5 log entries (`grep "^## \[" [WIKI_DIR]/wiki/log.md | tail -5`). List the files in raw/ (not .gitkeep, not raw/assets/). Mark each one that has no matching wiki/sources/<slug>.md as "not ingested". Find the date of the last lint entry (`grep "^## \[.*\] lint |" [WIKI_DIR]/wiki/log.md | tail -1`) and check whether the log has a bootstrap entry. Check whether the schema has a DIAGRAM workflow.
   - B: list the project files with `git ls-files`. Pick real files for the examples: README, docs/, ADRs, specs, main source folders. If the repo has no commits yet, say that bootstrap needs a first commit.
   - C: read nothing. Use generic examples and mark each one "(example)".
3. Show one table with these columns: Command | When to use it | What it produces | Example. One row per command, in this order:
   - setup: once, to create the wiki. Produces [WIKI_DIR]/ with AGENTS.md (the schema), raw/, wiki/index.md, wiki/log.md and wiki/overview.md, plus a pointer line in the root instruction file after my OK.
   - bootstrap: once, after setup, in a repo that already has code. Produces at most 15 pages that map the code, each with `code_paths` and `verified_at`.
   - update: when llm-wiki-agents publishes a new version. Brings the schema, the pointer line and the command wrappers up to date. Never touches raw/ or the wiki pages.
   - decision capture: once, after setup, if I want agents to keep the decisions I make in any task. Adds a "Decision capture" rule and the trigger `wiki decisions` to the schema. Paste prompts/06-decision-capture.md.
   - wiki ingest <path>: a new source in raw/. Produces a page in wiki/sources/, new or updated entity and concept pages, an updated index.md and a log entry.
   - wiki query <question>: a question about the project. Produces an answer that cites wiki pages. If the answer has lasting value, it offers to file it in wiki/syntheses/.
   - wiki lint [scope]: after a release, or once a week. Produces a numbered report: contradictions, broken links, orphan pages, pages made stale by later commits.
   - wiki doctor [scope]: after a big refactor, or when I inherit the repo. Produces a numbered audit of the docs and code that the wiki does not cover yet.
   - wiki diagram: to see how the pages connect, or to find a page and its neighbours. Produces [WIKI_DIR]/diagram.html, an interactive map of the pages that opens offline in a browser. Changes no wiki page.
   - wiki help: to see this table again. Read-only.
   Write the Example column as follows:
   - A: ingest uses a real file in raw/, preferably one not ingested yet. query asks a plausible question about a topic in index.md. lint and doctor use a real page or folder as scope only where it helps. Mark setup as "done", bootstrap as "done" if the log has a bootstrap entry, and decision capture as "done" if the schema has a "Decision capture" section. If the schema has no DIAGRAM workflow, the example for wiki diagram is "run update first". If the schema has triggers that are not in this list, add a row for each one, with the description from the schema.
   - B: ingest uses a real document from the repo, and says that it goes into raw/ first. query asks about a real module or folder.
   - C: generic examples, such as `wiki ingest knowledge/raw/meeting-notes.md` (example).
   For setup, bootstrap, update and decision capture, the example is the request in plain words, such as "set up an LLM Wiki", or the prompt file to paste.
4. End with one line, "Next step: <command> — <reason>":
   - A: ingest if raw/ has files that are not ingested; else lint if there is no lint entry or the last one is older than 7 days; else query.
   - B: setup, then bootstrap.
   - C: setup, then put a first source in raw/ and ingest it.
</task>

<constraints>
- Do NOT create, change or delete any file. Run only commands that read: ls, find, cat, grep, git ls-files, git log.
- Do not run any command from the table. Only show them.
- Keep it short: one line per cell, one example per command, one next step. No theory about the pattern.
- In states A and B, use only paths that you found. Never invent a file name. If no real file fits, use a generic example and mark it "(example)".
</constraints>

<done_when>
- `git status --short` is the same as before you started.
- You showed the state, the table and the next step. Then stop.
</done_when>
```
