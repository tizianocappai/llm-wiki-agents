# Token benchmark

Does `wiki query` use fewer tokens than asking the same question with no wiki? This benchmark measures it on real repositories and keeps the raw data, so anyone can check the numbers or run them again.

## Results so far

Sonnet (`claude-sonnet-5-5`), 10 questions × 2 conditions × 3 repetitions per fixture, medians.

| Fixture | QUERY workflow | Input tokens, no wiki | Input tokens, `wiki query` | Cost, no wiki | Cost, `wiki query` | Facts found (no wiki / wiki) | Wiki build cost |
|---|---|--:|--:|--:|--:|--:|--:|
| [herdr-automations](results/herdr-automations/claude-sonnet-5-5/RESULTS.md) | current (v4) | 36,886 | 57,576 | $0.043 | $0.087 | 100% / 100% | $1.82 |
| [herdr-automations](results/herdr-automations/claude-sonnet-5-5/archive/query-v3/RESULTS.md) | v3 | 36,886 | 48,917 | $0.043 | $0.057 | 100% / 100% | $1.30 |
| [herdr-automations](results/herdr-automations/claude-sonnet-5-5/archive/query-v2/RESULTS.md) | v2 | 36,886 | 41,266 | $0.043 | $0.057 | 100% / 100% | $1.30 |
| [herdr-automations](results/herdr-automations/claude-sonnet-5-5/archive/query-v1/RESULTS.md) | v1 | 36,886 | 72,256 | $0.043 | $0.074 | 100% / 100% | $1.30 |
| [Flask 3.1.3](results/flask/claude-sonnet-5-5/RESULTS.md) | current (v4) | 33,325 | 76,806 | $0.055 | $0.087 | 100% / 100% | $0.76 |
| [Flask 3.1.3](results/flask/claude-sonnet-5-5/archive/query-v1/RESULTS.md) | v1 | 33,325 | 82,291 | $0.055 | $0.070 | 100% / 90% | $0.51 |

**v1** read all of `knowledge/AGENTS.md`, then `index.md` and the pages, then appended to `log.md`: even a one-line lookup took about 8 turns and 70,000 input tokens. **v2** follows the QUERY steps in the root pointer line, reads only `index.md` and the pages that match, and writes nothing unless you file a synthesis: 43% fewer input tokens and 23% lower cost than v1. But it often stopped at "[not in wiki]": on `lookup-model-kinds` it found where the list is defined, not what it holds. **v3** is v2 plus one rule: a "[not in wiki]" part still gets an answer, read from the code. `lookup-model-kinds` went from 60% to 100% of the expected facts and `cross-cleanup` from 40% to 100%, for 19% more input tokens than v2 and the same median cost. **Current (v4)** changes the wiki and the query together: each `index.md` line carries 3–6 key terms, each page ends with a `Related:` line, bootstrap checks cheap facts before it marks them "[inferred]", and the query reads `index.md` and greps `wiki/` in the same turn. Both wikis were rebuilt. On Flask it found every expected fact (100% against 90% with v1) with 7% fewer input tokens. But on both fixtures it writes more to the prompt cache, about 16,500 tokens per session against 10,000 on herdr-automations, and cache writes cost more than reads: on herdr-automations input tokens rose 18% and cost 53% over v3 ($0.087 against $0.057), with the same facts found. The likely cause is the grep output and the larger index; the sessions keep no transcripts, so this is not verified.

With the current workflow, `wiki query` costs more than a plain question on every kind of question: 1.7× on cross-cutting questions ($0.100 against $0.059), and more on lookups and decisions, where the agent without a wiki finds the one file or ADR with a single `grep`. Overall it costs about 2× as much ($0.087 against $0.043) and finds the same facts, with every claim citing a wiki page or a file. v3 was cheaper on herdr-automations (1.3×, and 1.0× on cross-cutting questions).

Read the Flask result with care: the model knows Flask from its training data, so condition A often answered from memory. herdr-automations was created in August 2026, and the model does not know it.

## What it does

- **Fixtures** live in [`fixtures/<name>/`](fixtures/): `fixture.json` pins a public repository to a commit, `questions.json` holds the questions, and `wiki-snapshot/` holds the wiki that `build-wiki` made. The script clones the repository into `bench/.work/`, which git ignores. Both fixtures are MIT-licensed; their wiki snapshots copy and summarise their docs and code, under the license of each project.
- **Questions**: 10 per fixture, of three kinds: `lookup` (one fact in one file), `cross-cutting` (how parts fit together) and `decision` (why it was built that way). Each one lists the facts a correct answer must contain, checked against the code.
- **Two conditions**, each in a fresh copy of the fixture:
  - **A**: the plain question. No wiki and no pointer line.
  - **B**: `wiki query <question>`, with the wiki snapshot and the pointer line in `CLAUDE.md`.
- Every session runs headless (`claude -p --output-format json`) with the same model and the same tools: read, search, edit, and read-only shell commands. It ignores your own settings, `CLAUDE.md`, memory, MCP servers and skills, so condition B goes through `knowledge/AGENTS.md`, not the llm-wiki skill.
- For each run it records input tokens (cache reads and writes included), output tokens, cost, turns, and the share of expected facts in the answer. The report gives the median over the repetitions.

## Run it

You need git, Python 3.9 or later, and the `claude` CLI, logged in.

```bash
python3 bench/run.py build-wiki
```

```bash
python3 bench/run.py run --reps 3
```

```bash
python3 bench/run.py report
```

- `build-wiki` runs [setup](../prompts/01-setup.md) and [bootstrap](../prompts/03-bootstrap-existing-project.md) on the fixture, unattended. If `fixture.json` lists `ingest` paths, it copies those documents into `knowledge/raw/` and ingests them in one batch session. It saves the result to `wiki-snapshot/`; its cost is the wiki's one-time cost in the report.
- `run` skips results that already exist, so you can stop it and start it again. Use `--only <id>,<id>` for some questions, `--conds B` for one condition, `--force` to run them again.
- `report` writes `results/<fixture>/<model>/RESULTS.md`, with tables by kind and by question and the break-even point.
- Global options go before the command: `--fixture <name>` (default `herdr-automations`), `--model <id>` (default `claude-sonnet-5-5`), `--budget <usd>` to cap each session.

**Cost**: one fixture is 60 sessions plus the wiki build, about $4–5 with Sonnet. Opus costs more.

## Limits

- Two repositories and ten questions each. The results show a trend, not a law.
- Facts are checked with regular expressions: a correct answer in other words can score lower.
- Both fixtures keep their docs in the repository (Flask's `docs/`, herdr-automations' ADRs and `CONTEXT.md`), so condition A can find the "why" with `grep`. The benchmark does not measure knowledge that exists only in the wiki, such as decisions captured from agent sessions: there, condition A has nothing to find.
- The ingest runs as one batch session, which costs less than one session per document.
- Sessions do not use subagents, so the agent in A explores the code itself.
- Agents vary from run to run: compare medians, and use more repetitions if the spread is wide.
