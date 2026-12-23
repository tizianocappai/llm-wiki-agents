# Improving `wiki query` search

Research note, 2026-12-23. Question: how to improve the search logic of `wiki query`: a better index file, better links between pages, a specific model, or a different pattern?

Location: the repo had no folder for research notes (`docs/` holds only the guide and the showcase page), so this note starts `docs/research/`.

Constraint kept throughout: the skill fetches nothing at runtime ([SKILL.md:27](../../skills/llm-wiki/SKILL.md)). No recommendation below needs a download, a service or an index server.

## Summary

The benchmark already says where the cost is. On herdr-automations, `wiki query` takes 6 turns against 5 with no wiki, and 7 against 5 on lookups ([RESULTS.md](../../bench/results/herdr-automations/claude-sonnet-5-5/RESULTS.md)). A plain question with 2 turns costs 20,493 input tokens (`lookup-tick-interval`, condition A), so each turn re-reads roughly 10,000 tokens of system prompt and context. The index (3.3 KB, about 1,000 tokens) is cheap to read. The turns it adds are not. So the best levers cut turns and remove the reasons the agent must go to the code anyway. A different model or a retrieval stack would not.

Ranked by impact over cost:

1. **Read the index and grep in the same turn.** Change the QUERY step from "read index.md, then the pages that match" to "in one turn, read index.md and grep `wiki/` for the question's distinctive terms (identifiers, config keys, ADR numbers, file names)". This targets the lookup questions, where the no-wiki agent wins with a single grep. Change at [01-setup.md:43](../../prompts/01-setup.md), [01-setup.md:80](../../prompts/01-setup.md) and [SKILL.md:52](../../skills/llm-wiki/SKILL.md). Grounds: Claude Code retrieves "just-in-time" with glob and grep ([Anthropic, context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)); lexical matching finds exact identifiers that semantic search misses ([Anthropic, Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)); current Claude models run independent tool calls in parallel, and a prompt can push this to "about 100 percent" ([Anthropic, prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)).
2. **Put key terms in each index line.** Today an index line is a link and a topic summary ([01-setup.md:13](../../prompts/01-setup.md)), for example "[daemon](entities/daemon.md) — scheduler loop with side effects, notify, service". Add the few names a reader would search for: "… · `tickInterval`, `runner.Busy`, `service install`". The agent can then route from the index alone, without opening pages to check. Grounds: Karpathy's index is "each page listed with a link, a one-line summary" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)); llms.txt allows "a required markdown hyperlink, then optionally a `:` and notes about the file" ([llmstxt.org](https://llmstxt.org/)); semantic names beat opaque IDs for retrieval precision ([Anthropic, writing tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)).
3. **Stop leaving hedges that a query must resolve.** The two benchmark snapshots hold 22 "[inferred]" or "not verified" marks, for example "Tick interval is 30 seconds per ADR 0002 (title read, interval not verified in `daemon.go`)" in [daemon.md](../../bench/fixtures/herdr-automations/wiki-snapshot/knowledge/wiki/entities/daemon.md). In the benchmark, that mark sent the agent to the code to confirm a fact the wiki already held ([lookup-tick-interval-1.json](../../bench/results/herdr-automations/claude-sonnet-5-5/raw/B/lookup-tick-interval-1.json)). Bootstrap should check cheap facts (constants, defaults, file locations) before it marks them inferred ([03-bootstrap-existing-project.md:22](../../prompts/03-bootstrap-existing-project.md)), and LINT should list "[inferred]" claims as findings ([01-setup.md:45](../../prompts/01-setup.md)).
4. **Search docs, not only code, for "[not in wiki]" parts.** QUERY says to "read the code" for gaps ([01-setup.md:43](../../prompts/01-setup.md)). "Why" answers live in docs and ADRs, not in code. On Flask, whose wiki has no ingested docs, `why-context-locals` scored 0% with the wiki: the agent answered "from general knowledge" ([why-context-locals-1.json](../../bench/results/flask/claude-sonnet-5-5/raw/B/why-context-locals-1.json)). That run used QUERY v1, without the code fallback, so rerun it before you rely on it. Say "search the repository (code and docs) for those parts".
5. **Make "Related" links a rule, and use them for one hop only.** Some pages already end with a `Related:` line (7 pages in the herdr snapshot), but the schema does not ask for it ([01-setup.md:35](../../prompts/01-setup.md)). Make it a convention, check it in LINT, and let QUERY follow a link only when the page it read points to the answer elsewhere. Grounds: links are the "lightweight identifiers" that agents load at runtime ([context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)); Karpathy relies on cross-references and lints for "orphan pages with no inbound links" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)). Unverified: I found no primary study that measures how much explicit links help LLM navigation.
6. **Offer to patch the page, not only to file a synthesis.** When a "[not in wiki]" part is answered from the code, the cheapest fix for the next query is to add the fact to the page that should have held it. The agent already offered this unprompted in the benchmark run above. Filing answers back is part of Karpathy's pattern: "good answers can be filed back into the wiki as new pages" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)). Change at [01-setup.md:43](../../prompts/01-setup.md), with the same confirmation rule.

**Update:** recommendations 1, 2, 3 and 5, measured together, cut turns but raised cost; see "Measured: QUERY v4" below.

Each change can be measured with the existing benchmark (`python3 bench/run.py run --conds B --force`), as was done for QUERY v1 and v2 ([bench/README.md](../../bench/README.md)).

## Measured: QUERY v4

Update, 2026-12-23. Recommendations 1, 2, 3 and 5 went into the prompts together as QUERY v4 (commit 3469ad3): grep in the same turn as the index, key terms on each index line, cheap facts checked before "[inferred]", and a `Related:` line on every page with one hop at query time. Recommendations 4 (search docs, not only code) and 6 (patch the page) are not in yet. Both wikis were rebuilt with the new setup and bootstrap prompts, and condition B was run again: 3 repetitions × 10 questions per fixture, Sonnet 5.5. Condition A did not change, so it was not rerun. Results: [herdr-automations](../../bench/results/herdr-automations/claude-sonnet-5-5/RESULTS.md), [Flask](../../bench/results/flask/claude-sonnet-5-5/RESULTS.md). Earlier runs are in `archive/query-v3` and `archive/query-v1`.

**Did the wiki follow the new rules?** Yes. Medians and counts from the snapshots:

| | herdr-automations before → v4 | Flask before → v4 |
|---|--:|--:|
| Pages with a `Related:` line | 7 of 36 → 32 of 32 | 3 of 16 → 14 of 14 |
| "[inferred]" or "not verified" marks | 8 → 1 | 4 → 1 |
| index.md size | 3,323 → 5,176 bytes | 1,501 → 2,134 bytes |
| Whole wiki, all markdown | 60.8 KB → 67.5 KB | 18.7 KB → 17.7 KB |
| Wiki build cost | $1.30 → $1.82 | $0.51 → $0.76 |

**What it did to queries:**

| Condition B, median | herdr v3 → v4 | Flask v1 → v4 |
|---|--:|--:|
| Input tokens | 48,917 → 57,576 (+18%) | 82,291 → 76,806 (−7%) |
| Cache writes per session | 9,982 → 16,524 | 10,779 → 14,571 |
| Cost | $0.057 → $0.087 (+53%) | $0.070 → $0.087 (+24%) |
| Facts found | 100% → 100% | 90% → 100% |
| Cost against no wiki | 1.3× → 2.0× | 1.3× → 1.6× |

- **Turns went down, as predicted.** On herdr, 6 of 10 questions took fewer turns: `lookup-tick-interval` 6 → 4, `lookup-history-file` 8 → 6, `why-dropped-not-queued` 5 → 3. Only `cross-cleanup` (4 → 6) and `cross-catch-up` (6 → 7) took more.
- **Cost went up anyway.** Cache writes rose on every herdr question, for example `lookup-tick-interval` from 9,674 to 18,340 tokens and `cross-cleanup` from 8,660 to 22,527. Cache writes cost more than plain input and much more than cache reads. So `lookup-tick-interval` used the same input tokens with 2 fewer turns and still cost $0.089 against $0.056. The summary assumed each turn re-reads about 10,000 tokens, so fewer turns should mean lower cost. That assumption was wrong: what costs is new content entering the context, not the number of turns.
- **Likely sources of the new content**, not verified because the sessions keep no transcripts: the output of the parallel grep with two or three synonyms, which matches many lines across many pages; the index, 56% larger; and a wiki 11% larger in fewer pages (32 against 36), so each page read brings more text. On Flask the wiki shrank, yet cache writes still rose, which points more at the grep than at page size.
- **Accuracy.** On Flask, `why-context-locals` went from 0% to 100% and `why-explicit-app` from 75% to 100%; the code fallback helps even without recommendation 4. But the Flask baseline is v1, which had no code fallback, so the gain cannot be credited to v4 alone. On herdr, `cross-single-daemon` went from 67% to 100% and `why-no-auto-cleanup` from 100% to 75%, a single fact in 2 of 3 runs.

**What to try next**, measured one change at a time, not bundled:

1. Restrict the grep to the list of files that match (`grep -rliE`), then read the pages. The agent gets file names, not matching lines.
2. Cap the key terms at 3 per index line, or drop them, and check whether the index alone still routes lookups.
3. Keep the bootstrap changes (`Related:`, fewer "[inferred]"), which cost only at build time, and measure them without the grep step.

## 1. The index file

**What it holds today.** Headings Overview, Sources, Entities, Concepts, Syntheses ([01-setup.md:27](../../prompts/01-setup.md)); one link and a one-line summary per page ([01-setup.md:13](../../prompts/01-setup.md)). Page frontmatter has `type`, `sources`, `updated`, and optionally `code_paths` and `verified_at` ([01-setup.md:35](../../prompts/01-setup.md)). The herdr index is 3,323 bytes for 36 pages; the Flask index is 1,501 bytes.

**What to add, in order of value:**

- **Key terms per line** (recommendation 2). Identifiers, config keys and file names are what lookup questions contain. A topic summary rarely does: "What is the default value of PERMANENT_SESSION_LIFETIME?" ([flask questions](../../bench/fixtures/flask/questions.json)) has no match in the Flask index line "[Config](entities/config.md) — `Config` dict and its loaders". Keep it short: three to six terms, so the index stays one screen per section.
- **Aliases**, only where a concept has a second common name (for example "context locals" for "Contexts and proxies"). Put them in the same index line, not in frontmatter: QUERY reads the index, not the frontmatter.
- **Not worth adding to the index:** tags, last-updated dates and page type. The type is already the heading. Dates are in the frontmatter, where LINT uses them. Anthropic notes that timestamps can signal relevance ([context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)), but a project wiki answers about the current code, and `verified_at` already covers staleness.

**Tiered index (index of indexes).** llms.txt groups links into H2 sections, each "containing an optional brief summary paragraph followed by a 'file list'" ([llmstxt.org](https://llmstxt.org/)). Agent Skills use the same idea in three levels: metadata, then the body, then linked files "only as needed", like "a well-organized manual that starts with a table of contents" ([Anthropic, Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)). The wiki already has two levels (index, pages) plus overview.md. Split the index per section only when it grows past what one read handles well. Karpathy reports one index "works surprisingly well at moderate scale (~100 sources, ~hundreds of pages)" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)). A rule of thumb that LINT could report: the index is over about 300 lines. That threshold is my estimate, not a measured one.

## 2. Links between pages

- **Format.** Keep relative markdown links. The schema chose them so they work on GitHub and Obsidian ([01-setup.md:35](../../prompts/01-setup.md)); Obsidian supports both formats and has a setting to turn wikilinks off ([Obsidian help, links](https://obsidian.md/help/links)). A markdown link is also a path the agent can pass straight to its read tool, which a `[[wikilink]]` is not.
- **Related / see also.** Recommendation 5. Three to five links, at the end of the page, to pages a reader of this page most often needs next.
- **Backlinks sections.** Not recommended. They duplicate what grep finds (`grep -rl "entities/daemon.md" wiki/`), and every ingest would have to keep them in step. Obsidian computes backlinks itself.
- **Graph traversal at query time.** One hop, on demand (recommendation 5). A multi-hop walk adds one turn per hop, which is the cost driver identified in the summary.
- **Evidence.** Interface design changes agent results ([SWE-agent, arXiv:2405.15793](https://arxiv.org/abs/2405.15793)), and links are the kind of reference Anthropic recommends agents load just in time ([context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Unverified: no primary source I found measures the gain from explicit page links for LLM question answering.

## 3. Search mechanics without infrastructure

- **Grep first.** Claude Code's own model is a hybrid: CLAUDE.md is "naively dropped into context up front", while "primitives like glob and grep allow it to navigate its environment and retrieve files just-in-time" ([context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). Its Grep tool "is built on ripgrep"; on macOS, Linux and WSL, Claude searches with `find` and `grep` through Bash, which "run embedded versions of `bfs` and `ugrep`" ([Claude Code tools reference](https://code.claude.com/docs/en/tools-reference)). So grep is available in every Claude Code install with no setup, and in any other coding agent with a shell.
- **Same turn as the index.** The no-wiki agent answers `lookup-tick-interval` in 2 turns; the wiki agent takes 6 ([RESULTS.md](../../bench/results/herdr-automations/claude-sonnet-5-5/RESULTS.md)). Index read and grep do not depend on each other, so they belong in one parallel turn ([prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)). Grep `wiki/` first; grep the code only for the parts the wiki does not cover.
- **BM25 versus the LLM reading the index.** BM25 is "lexical matching to find precise word or phrase matches", strong on identifiers such as "Error code TS-999" ([Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)). For a wiki of tens of pages, grep for the distinctive terms plus the index gives the same exact-match benefit with no ranking code. A small BM25 script could be bundled in the skill later, since skills can ship code that "Claude can run … without loading either the script or the PDF into context" ([Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)). It would not work in the setup-prompt path, which has no skill files, so it is not a default.
- **Frontmatter.** Useful for LINT and DOCTOR (`code_paths`, `verified_at`), not for routing: QUERY never reads frontmatter before it opens a page. Obsidian's Dataview can query it for humans ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)).
- **Embeddings.** Not worth it at this size. The whole herdr wiki is about 53 KB, roughly 13,000 tokens. Anthropic's advice: "If your knowledge base is smaller than 200,000 tokens (about 500 pages of material)" you can put it all in the prompt and skip retrieval ([Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)). Karpathy's index approach exists to avoid "embedding-based RAG infrastructure"; he suggests [qmd](https://github.com/tobi/qmd) only "as the wiki grows" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)). qmd downloads three GGUF models (about 300 MB, 640 MB and 1.1 GB) "from HuggingFace" on first use ([qmd README](https://github.com/tobi/qmd)), so the skill must never install or run it. The guide's current wording, an optional tool for the user past about 100 sources ([guide.md:48](../guide.md)), is the right place for it.

## 4. Model choice

- **Current models.** Anthropic lists Claude Fable 5.2, Opus 5.6, Sonnet 5.6 and Haiku 5.5 as the latest models; Opus 5.5 and Sonnet 5.5 are still listed under all models ([models overview](https://platform.claude.com/docs/en/models/overview)). The brief named Opus 5.5 and Sonnet 5.5 as current: they have newer versions. Haiku 5.5 is described "for high-volume, latency-sensitive tasks such as classification, extraction, and routing", priced "from $0.10 / input MTok", against $2 for Sonnet 5.6 (same page). The benchmark ran on `claude-sonnet-5-5`.
- **Routing to a cheaper model is a documented pattern.** "Routing classifies an input and directs it to a specialized followup task", for example sending easy questions to Haiku and hard ones to Sonnet ([Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)).
- **Why not for `wiki query`, by default:**
  - The routing step (index to page list) costs about 1,000 tokens of index. The cost is in turns and in the session context, not in the routing judgement.
  - A subagent starts with "fresh context" and a "separate cache", unlike a fork ([Claude Code subagents](https://code.claude.com/docs/en/sub-agents)). A Haiku router adds its own system prompt and at least one round trip to save a decision the main model makes in the same turn.
  - A skill's `model` field applies "when you run this skill with `/name`… When Claude runs the skill, the session keeps its model" ([Claude Code skills](https://code.claude.com/docs/en/skills)). Triggered by the words `wiki query`, it would not switch model.
  - The schema targets any coding agent ([01-setup.md:17](../../prompts/01-setup.md)). Model fields are Claude Code only.
- **What a user can do instead.** Run the whole session on a cheaper model, or define a project subagent named `Explore` with `model: haiku`, which overrides the built-in one ([Claude Code subagents](https://code.claude.com/docs/en/sub-agents)). Both are user choices, not skill defaults. The benchmark supports `--model <id>`, so a Haiku 5.5 run would show whether answers keep their facts ([bench/README.md](../../bench/README.md)). Not measured yet.

## 5. Alternative patterns

| Pattern | Fit | Verdict |
|---|---|---|
| Two-stage route-then-read | It is the current design ([01-setup.md:43](../../prompts/01-setup.md)), Karpathy's "reads the index first… then drills into them" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)) | Keep; merge the first stage with grep (recommendation 1) |
| Query rewriting / synonym expansion | HyDE writes a hypothetical document to embed ([arXiv:2212.10496](https://arxiv.org/abs/2212.10496)); qmd expands queries with a 1.7B model ([qmd](https://github.com/tobi/qmd)) | No extra LLM call. Let the agent put two or three synonyms in the same grep (`grep -riE "tick|interval|poll"`), and add aliases to the index |
| Answer caching (file answers back) | Karpathy: answers "shouldn't disappear into chat history" ([gist](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)); already offered in QUERY | Keep, and add page patching (recommendation 6) |
| RAPTOR-style summary tree | Recursive "embedding, clustering, and summarizing" into a tree ([arXiv:2401.18059](https://arxiv.org/abs/2401.18059)) | The wiki already has the tree by hand: overview.md, index lines, pages. No clustering needed |
| GraphRAG-lite | An LLM-built entity graph and "community summaries", aimed at "global sensemaking questions" on corpora "in the 1-million-token range" ([arXiv:2404.16130](https://arxiv.org/abs/2404.16130)) | Entity and concept pages with links are already a hand-made graph. The benchmark's questions are local, not global |
| Subagent for exploration | Subagents return "a condensed, distilled summary… (often 1,000-2,000 tokens)" ([context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)) | Useful only when the "[not in wiki]" part needs a wide code search. Not for the wiki part |

## What not to do

- **No embeddings, vector store or local model in the skill.** The corpus is far under 200,000 tokens ([Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)), and any model download breaks the no-runtime-fetch rule ([SKILL.md:27](../../skills/llm-wiki/SKILL.md)).
- **No Haiku router subagent by default.** It adds a context and a round trip to save a cheap decision, and the skill cannot switch model when triggered by text (section 4).
- **No GraphRAG or RAPTOR build step.** Both need an LLM indexing pass over the corpus, and both target corpora far larger than a project wiki (section 5). The ingest already does the summarising.
- **No wikilinks.** They break on GitHub ([01-setup.md:35](../../prompts/01-setup.md)) and are not paths the agent can read directly.
- **No backlink sections maintained by hand.** Grep gives them for free; hand-kept lists drift.
- **No "read every page" default.** It works for a 13,000-token wiki but grows with the wiki, and models use information worse when it sits in the middle of a long context ([Lost in the Middle, arXiv:2307.03172](https://arxiv.org/abs/2307.03172)). It could be tried as a benchmark variant for small wikis, not as a rule.
- **No multi-hop link walks.** Each hop is a turn, and turns are the main cost (summary).

## Unverified or not measured

- The per-turn cost (about 10,000 tokens) is my estimate from one run pair in the benchmark, not a documented figure. The v4 run shows that cost follows cache writes more than turns.
- Recommendations 1, 2, 3 and 5 were benchmarked together as QUERY v4 (section "Measured: QUERY v4"), not one at a time, so their separate effects are unknown. Recommendations 4 and 6 are not measured.
- Flask was rerun with v4: `why-context-locals` now finds every expected fact. Its baseline is v1, so v2 and v3 were never measured on Flask.
- No primary source measures the benefit of explicit page links for LLM navigation.
- The 300-line threshold for splitting the index is my estimate.
- I did not find a first-party Anthropic statement that Claude Code chose agentic search over a vector index; I cite only what the context engineering post and the tools reference say.

## Sources

Repository:
- [prompts/01-setup.md](../../prompts/01-setup.md), [prompts/03-bootstrap-existing-project.md](../../prompts/03-bootstrap-existing-project.md), [skills/llm-wiki/SKILL.md](../../skills/llm-wiki/SKILL.md)
- [bench/README.md](../../bench/README.md), [herdr-automations RESULTS.md](../../bench/results/herdr-automations/claude-sonnet-5-5/RESULTS.md), [Flask RESULTS.md](../../bench/results/flask/claude-sonnet-5-5/RESULTS.md), wiki snapshots in [bench/fixtures/](../../bench/fixtures/)
- Commits e5f99d8 ("Make wiki query read only the index and matching pages"), 5ef0d6a ("Add a token benchmark for wiki query") and 3469ad3 (QUERY v4 and its benchmark run)

External, primary:
- Karpathy, LLM Wiki gist: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- llms.txt specification: https://llmstxt.org/
- Anthropic, Effective context engineering for AI agents: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Anthropic, Introducing Contextual Retrieval: https://www.anthropic.com/news/contextual-retrieval
- Anthropic, Building effective agents: https://www.anthropic.com/engineering/building-effective-agents
- Anthropic, Equipping agents for the real world with Agent Skills: https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- Anthropic, Writing effective tools for agents: https://www.anthropic.com/engineering/writing-tools-for-agents
- Claude docs, Models overview: https://platform.claude.com/docs/en/models/overview
- Claude docs, Prompting best practices: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- Claude Code docs, Subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code docs, Skills: https://code.claude.com/docs/en/skills
- Claude Code docs, Tools reference: https://code.claude.com/docs/en/tools-reference
- Obsidian help, Internal links: https://obsidian.md/help/links
- qmd README: https://github.com/tobi/qmd
- Sarthi et al., RAPTOR, arXiv:2401.18059: https://arxiv.org/abs/2401.18059
- Edge et al., From Local to Global: A Graph RAG Approach, arXiv:2404.16130: https://arxiv.org/abs/2404.16130
- Gao et al., Precise Zero-Shot Dense Retrieval without Relevance Labels (HyDE), arXiv:2212.10496: https://arxiv.org/abs/2212.10496
- Liu et al., Lost in the Middle, arXiv:2307.03172: https://arxiv.org/abs/2307.03172
- Yang et al., SWE-agent, arXiv:2405.15793: https://arxiv.org/abs/2405.15793
