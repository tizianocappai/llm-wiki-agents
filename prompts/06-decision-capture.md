# Prompt 6 — Decision capture

For a wiki that is already set up. It adds a "Decision capture" rule to the schema, so every coding agent that works in the repo files the decisions you make during a session (in chat, while coding, in any task) as wiki pages with their context, after your OK. The rule is plain markdown in the schema, so it works with any agent. It shows every diff and waits for your OK before it writes. Start the agent from the repo root, replace `[WIKI_DIR]` (or leave it empty to find it), and paste the block below.

```
<context>
This repository may use the LLM Wiki pattern (https://github.com/tizianocappai/llm-wiki-agents).
Its schema lives in [WIKI_DIR]/AGENTS.md (if left empty, find it as in step 1). The schema defines
page types (source|entity|concept|synthesis|overview), the log format
`## [YYYY-MM-DD] <operation> | <title>`, and the rules: never modify raw/, every claim cites
wiki/sources/<slug>.md, contradictions are never resolved silently.
Problem: decisions made during agent sessions (in chat, while coding, in any task) are lost when
the session ends. I want every coding agent that works in this repo to file them in the wiki,
with the context that explains them. The rule must work with any agent, so it lives in the
schema as plain markdown, not in hooks or tool-specific files.
</context>

<task>
1. Detect. If [WIKI_DIR] is given, use it. If not, search `git ls-files` for an AGENTS.md that
   defines the triggers "wiki ingest" and "wiki query" and sits next to wiki/index.md and
   wiki/log.md. Report: the wiki path, which agent you are, and which root instruction files
   exist (AGENTS.md, CLAUDE.md, GEMINI.md, .cursor/rules/, .github/copilot-instructions.md).
   - No wiki found: stop. Say LLM Wiki is not installed and point to prompts/01-setup.md.
   - The schema already has a "Decision capture" section: stop and show it.

2. Propose a "## Decision capture" section for [WIKI_DIR]/AGENTS.md with these rules:
   - Scope: it applies in EVERY task in this repo, not only wiki tasks.
   - What counts as a decision: a choice between alternatives with a lasting effect:
     architecture, data model, dependencies added or rejected, conventions, API or interface
     shape, scope (in/out), rejected approaches, trade-offs accepted. Not a decision: naming,
     formatting, temporary debugging, steps that follow from an earlier decision.
   - Who decides: the user. An option you proposed becomes a decision only when the user
     accepts it, explicitly or by telling you to implement it. Never record your own
     unconfirmed choices.
   - When: keep a running list while you work. Do NOT write to the wiki mid-task. At the end
     of the task, or when the user types "wiki decisions", show the numbered list (title,
     one-line decision, reason as stated) and ask once: "all / pick numbers / none". Write
     only after the user's answer.
   - Session source: create wiki/sources/session-<YYYY-MM-DD>-<slug>.md (type: source) with
     date, agent name, branch, full HEAD SHA (`git rev-parse HEAD`), a 2–4 line task summary
     and links to the decision pages. It is the citation for those pages. Never touch raw/.
   - Decision page: wiki/decisions/<YYYY-MM-DD>-<slug>.md. Frontmatter: type: decision,
     sources, updated, status (accepted|superseded), decided_by (user|user+agent), and when
     they apply supersedes, superseded_by, code_paths, verified_at. Body sections:
     ## Context (the problem, constraints, what triggered the decision)
     ## Options considered (each option, and why it was rejected)
     ## Decision
     ## Consequences (what changes, follow-ups, risks accepted)
     ## Related (links to the entity and concept pages it affects)
   - Grounding: write only what was said in the session or what you checked in the code.
     If a reason was not stated, write "[reason not stated]" and ask; never invent one.
   - Conflicts: if a new decision contradicts an existing decision page or a claim on
     another page, do not overwrite. Propose marking the old page superseded (status +
     superseded_by/supersedes links both ways) and ask. If unclear, record both in
     "## Open contradictions" of the affected page.
   - After writing: add a link to the decision from every entity/concept page it affects;
     add it to index.md under "Decisions"; append `## [YYYY-MM-DD] decision | <title>` to
     wiki/log.md.

3. Propose the matching schema edits: add `decision` to the page types and to the log
   operations; add the trigger `"wiki decisions"` (shows the pending list, step 2 "When");
   add LINT coverage for decision pages with stale `code_paths`; add a "Decisions" heading
   to wiki/index.md; create wiki/decisions/.gitkeep.

4. Root pointer. The current pointer line fires only "before any wiki task", so agents
   will not read the schema during normal coding. Propose adding this line to the root
   instruction file your tool reads (and to AGENTS.md at the root, if it exists). It is
   optional: if I say no, skip it and tell me how to add it myself:
   "When the user makes a lasting decision in any task, follow 'Decision capture' in
   [WIKI_DIR]/AGENTS.md."
</task>

<constraints>
- Show the exact diff of every file and WAIT for my OK before writing anything.
- Touch only: [WIKI_DIR]/AGENTS.md (append the section and the edits of step 3, never
  rewrite other sections), [WIKI_DIR]/wiki/index.md (add the heading),
  [WIKI_DIR]/wiki/log.md (append the setup entry of done_when),
  [WIKI_DIR]/wiki/decisions/.gitkeep, and the root pointer lines of step 4, after my
  explicit yes. Never change any other line of a root instruction file.
- Do not backfill past decisions from git history. No scripts, hooks, dependencies or CI.
- If a file you need to change does not match what step 1 found, stop and ask.
</constraints>

<done_when>
- `grep -n "Decision capture\|decision" [WIKI_DIR]/AGENTS.md` shows the section, the type,
  the log operation and the trigger.
- `grep -n "Decisions" [WIKI_DIR]/wiki/index.md` returns the heading.
- wiki/log.md ends with `## [TODAY] setup | Add decision capture`.
- You show these outputs and the list of files you changed outside [WIKI_DIR], then stop.
</done_when>
```
