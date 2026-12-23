#!/usr/bin/env python3
"""Token benchmark: the same questions about a pinned public repo, asked to
Claude Code with `wiki query` (condition B), without a wiki (condition A), and
with no tools and no repo at all (condition C, what the model knows by itself).

    python3 bench/run.py build-wiki      # setup + bootstrap (+ ingest) on the fixture, once
    python3 bench/run.py run --reps 3    # ask every question in A, B and C
    python3 bench/run.py report          # write bench/results/<fixture>/<model>/RESULTS.md

Each fixture lives in bench/fixtures/<name>/: fixture.json, questions.json and
the wiki-snapshot/ that build-wiki writes. Pick one with --fixture <name>.

Standard library only. Needs git and the `claude` CLI, logged in.
"""
from __future__ import annotations

import argparse
import datetime
import json
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

BENCH = Path(__file__).resolve().parent
REPO = BENCH.parent
WORK = BENCH / ".work"
FIXTURES = BENCH / "fixtures"
RESULTS = BENCH / "results"

DEFAULT_FIXTURE = "herdr-automations"
DEFAULT_MODEL = "claude-sonnet-5-5"
TIMEOUT_S = 1800
POINTER = (
    "## Knowledge wiki — Before any wiki task, read knowledge/AGENTS.md. "
    "Triggers: wiki ingest, wiki query, wiki lint, wiki doctor, wiki help.\n"
)

READ_ONLY_BASH = [
    "Bash(git log:*)", "Bash(git rev-parse:*)", "Bash(git ls-files:*)",
    "Bash(grep:*)", "Bash(find:*)", "Bash(ls:*)", "Bash(cat:*)",
    "Bash(head:*)", "Bash(tail:*)", "Bash(wc:*)", "Bash(date:*)",
]
# Same tools in both conditions. Condition B needs Edit/Write to append to log.md.
QUERY_ALLOWED = ["Read", "Glob", "Grep", "Edit", "Write"] + READ_ONLY_BASH
BUILD_ALLOWED = QUERY_ALLOWED + ["Bash(mkdir:*)", "Bash(touch:*)"]

# Condition C replaces Claude Code's system prompt, which describes tools that C
# does not have: without this the model writes tool calls as plain text.
PLAIN_SYSTEM = ("You are a helpful assistant. You have no tools and no access to any "
                "files or repository. Answer the question from what you know.")

INGEST = """wiki ingest knowledge/raw/

Batch: ingest every file under knowledge/raw/ except .gitkeep files, one source
after another, in this session. Follow the INGEST workflow of knowledge/AGENTS.md
for each source.
"""

UNATTENDED = """UNATTENDED BENCHMARK RUN. No human will read or answer your messages.
Wherever the instructions below say to wait for my confirmation, my OK or my answer,
treat it as given and continue to the end: choose the recommended or default option
and approve your own proposals. [WIKI_DIR] is knowledge/. In setup step 4, create
knowledge/CLAUDE.md and append the pointer line to the root CLAUDE.md (create it if
it does not exist). Skip setup step 5 (custom commands).

"""


def load_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def run(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, text=True, capture_output=True, **kw)


def claude_version() -> str:
    return run(["claude", "--version"]).stdout.strip()


class Fixture:
    def __init__(self, name: str):
        self.name = name
        self.dir = FIXTURES / name
        if not (self.dir / "fixture.json").exists():
            sys.exit(f"no fixture {name!r} in {FIXTURES.relative_to(REPO)}")
        self.meta = load_json(self.dir / "fixture.json")
        self.questions = load_json(self.dir / "questions.json")["questions"]
        # A fixture can reuse another fixture's wiki and add pages on top of it
        # (wiki-overlay/): the knowledge in those pages exists only in the wiki.
        self.wiki_from = self.meta.get("wiki_from")
        self.snapshot = (FIXTURES / self.wiki_from if self.wiki_from else self.dir) / "wiki-snapshot"
        self.overlay = self.dir / "wiki-overlay"
        self.clone = WORK / f"fixture-{name}"

    def ensure_clone(self) -> None:
        fx = self.meta
        if not (self.clone / ".git").exists():
            WORK.mkdir(exist_ok=True)
            print(f"cloning {fx['repo']} at {fx['commit']}")
            run(["git", "init", "-q", str(self.clone)])
            run(["git", "fetch", "-q", "--depth", "1", fx["repo"], fx["commit"]], cwd=self.clone)
            run(["git", "checkout", "-q", "FETCH_HEAD"], cwd=self.clone)
        head = run(["git", "rev-parse", "HEAD"], cwd=self.clone).stdout.strip()
        if head != fx["commit"]:
            sys.exit(f"fixture is at {head}, expected {fx['commit']}")

    def fresh_copy(self, dest: Path, with_wiki: bool) -> None:
        if dest.exists():
            shutil.rmtree(dest)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(self.clone, dest, symlinks=True)
        if with_wiki:
            if not (self.snapshot / "knowledge" / "AGENTS.md").exists():
                sys.exit("no wiki snapshot: run `python3 bench/run.py build-wiki` first")
            shutil.copytree(self.snapshot / "knowledge", dest / "knowledge")
            shutil.copy(self.snapshot / "CLAUDE.md", dest / "CLAUDE.md")
            self.apply_overlay(dest)

    def apply_overlay(self, dest: Path) -> None:
        """Copy wiki-overlay/ over the wiki; a `<name>.append.md` file is
        appended to `<name>.md` instead of replacing it."""
        if not self.overlay.is_dir():
            return
        for src in sorted(p for p in self.overlay.rglob("*") if p.is_file()):
            rel = src.relative_to(self.overlay)
            if src.name.endswith(".append.md"):
                target = dest / rel.with_name(src.name[:-len(".append.md")] + ".md")
                with target.open("a", encoding="utf-8") as fh:
                    fh.write(src.read_text(encoding="utf-8"))
            else:
                target = dest / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(src, target)

    def build_dir(self, model: str) -> Path:
        return RESULTS / (self.wiki_from or self.name) / model / "build"

    def results(self, model: str) -> Path:
        return RESULTS / self.name / model


def claude(prompt: str, cwd: Path, model: str, allowed: list[str],
           budget: float | None, tools: str = "Read,Glob,Grep,Edit,Write,Bash",
           system: str | None = None) -> dict:
    """Run one headless session, isolated from the user's own settings,
    CLAUDE.md, memory, MCP servers and skills. Returns the CLI's JSON."""
    cmd = [
        "claude", "-p", "--output-format", "json", "--model", model,
        "--no-session-persistence", "--setting-sources", "project",
        "--strict-mcp-config", "--disable-slash-commands",
        "--permission-mode", "acceptEdits",
        "--tools", tools,
    ]
    if allowed:
        cmd += ["--allowedTools", *allowed]
    if system:
        cmd += ["--system-prompt", system]
    if budget:
        cmd += ["--max-budget-usd", str(budget)]
    proc = subprocess.run(cmd, input=prompt, cwd=cwd, text=True,
                          capture_output=True, timeout=TIMEOUT_S)
    try:
        # Keep the local path, and the user name in it, out of saved results.
        return json.loads(proc.stdout.replace(str(WORK), "<work>"))
    except json.JSONDecodeError:
        return {"is_error": True, "result": "",
                "error": (proc.stderr or proc.stdout)[-2000:]}


def metrics(out: dict) -> dict:
    mu = out.get("modelUsage") or {}
    total = lambda k: sum(v.get(k, 0) for v in mu.values())
    inp = total("inputTokens") + total("cacheReadInputTokens") + total("cacheCreationInputTokens")
    return {
        "input_tokens": inp,
        "output_tokens": total("outputTokens"),
        "cache_read_tokens": total("cacheReadInputTokens"),
        "cost_usd": out.get("total_cost_usd", 0.0),
        "turns": out.get("num_turns", 0),
        "duration_ms": out.get("duration_ms", 0),
        "permission_denials": len(out.get("permission_denials") or []),
        "is_error": bool(out.get("is_error")),
    }


def prompt_block(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^```\n(.*?)^```", text, re.S | re.M)
    if not m:
        sys.exit(f"no prompt block in {path}")
    return m.group(1)


# ---------------------------------------------------------------- build-wiki

def cmd_build_wiki(args) -> None:
    f = Fixture(args.fixture)
    if f.wiki_from:
        sys.exit(f"{f.name} reuses the wiki of {f.wiki_from}: "
                 f"run `python3 bench/run.py --fixture {f.wiki_from} build-wiki`")
    f.ensure_clone()
    fx = f.meta
    dest = WORK / f"build-{f.name}"
    f.fresh_copy(dest, with_wiki=False)
    out_dir = f.results(args.model) / "build"
    out_dir.mkdir(parents=True, exist_ok=True)
    steps = [("setup", prompt_block(REPO / "prompts" / "01-setup.md")),
             ("bootstrap", prompt_block(REPO / "prompts" / "03-bootstrap-existing-project.md"))]
    if fx.get("ingest"):
        steps.append(("ingest", INGEST))
    for step, body in steps:
        if step == "ingest":
            # What a user would do after bootstrap: copy the project's docs into raw/.
            for rel in fx["ingest"]:
                for src in sorted(dest.glob(rel)):
                    target = dest / "knowledge" / "raw" / src.relative_to(dest)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy(src, target)
        print(f"{step}…", flush=True)
        out = claude(UNATTENDED + body, dest, args.model, BUILD_ALLOWED, args.budget)
        rec = {"step": step, "model": args.model, "claude": claude_version(),
               "date": datetime.date.today().isoformat(),
               "fixture": fx["commit"], "metrics": metrics(out), "output": out}
        (out_dir / f"{step}.json").write_text(json.dumps(rec, indent=2))
        print(f"  {rec['metrics']}")
        if rec["metrics"]["is_error"]:
            sys.exit(f"{step} failed: {out.get('error') or out.get('result')}")
    if not (dest / "knowledge" / "AGENTS.md").exists():
        sys.exit("bootstrap did not produce knowledge/AGENTS.md")
    snap = f.snapshot
    if snap.exists():
        shutil.rmtree(snap)
    shutil.copytree(dest / "knowledge", snap / "knowledge")
    root = dest / "CLAUDE.md"
    if root.exists() and "knowledge/AGENTS.md" in root.read_text(encoding="utf-8"):
        shutil.copy(root, snap / "CLAUDE.md")
    else:
        print("warning: the agent wrote no root pointer; using the standard line")
        (snap / "CLAUDE.md").write_text(POINTER, encoding="utf-8")
    print(f"wiki snapshot saved to {snap.relative_to(REPO)}")


# ----------------------------------------------------------------------- run

def score(answer: str, facts: list[str]) -> list[bool]:
    return [bool(re.search(f, answer, re.I)) for f in facts]


def cmd_run(args) -> None:
    f = Fixture(args.fixture)
    f.ensure_clone()
    fx = f.meta
    qs = f.questions
    if args.only:
        wanted = set(args.only.split(","))
        qs = [q for q in qs if q["id"] in wanted]
    version = claude_version()
    for rep in range(1, args.reps + 1):
        for q in qs:
            for cond in args.conds.split(","):
                path = f.results(args.model) / "raw" / cond / f"{q['id']}-{rep}.json"
                if path.exists() and not args.force:
                    continue
                dest = WORK / "runs" / f.name / cond / f"{q['id']}-{rep}"
                prompt = f"wiki query {q['question']}" if cond == "B" else q["question"]
                if cond == "C":
                    # Baseline: no tools, in an empty temporary folder outside any git
                    # repository, so neither the folder name, git status nor the auto
                    # memory of this repo reaches the session.
                    dest = Path(tempfile.mkdtemp(prefix="bench-"))
                    tools, allowed, system = "", [], PLAIN_SYSTEM
                else:
                    f.fresh_copy(dest, with_wiki=(cond == "B"))
                    tools, allowed, system = "Read,Glob,Grep,Edit,Write,Bash", QUERY_ALLOWED, None
                print(f"[rep {rep}] {cond} {q['id']}…", end=" ", flush=True)
                out = claude(prompt, dest, args.model, allowed, args.budget, tools, system)
                m = metrics(out)
                hits = score(out.get("result") or "", q["facts"])
                rec = {"id": q["id"], "kind": q["kind"], "cond": cond, "rep": rep,
                       "model": args.model, "claude": version,
                       "date": datetime.date.today().isoformat(),
                       "fixture": fx["commit"], "metrics": m,
                       "facts_hit": hits, "score": sum(hits) / len(hits),
                       "answer": out.get("result") or "", "output": out}
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(json.dumps(rec, indent=2))
                print(f"{m['input_tokens']:,} in · ${m['cost_usd']:.3f} · "
                      f"{m['turns']} turns · facts {sum(hits)}/{len(hits)}"
                      + (" · ERROR" if m["is_error"] else ""))
                shutil.rmtree(dest, ignore_errors=True)


# -------------------------------------------------------------------- report

def med(xs):
    return statistics.median(xs) if xs else 0


def cmd_report(args) -> None:
    f = Fixture(args.fixture)
    base = f.results(args.model)
    recs = [load_json(p) for p in sorted((base / "raw").glob("*/*.json"))]
    recs = [r for r in recs if not r["metrics"]["is_error"]]
    if not recs:
        sys.exit(f"no results in {base / 'raw'}")
    fx = f.meta
    qs = f.questions

    def pick(cond, kind=None, qid=None):
        return [r for r in recs if r["cond"] == cond
                and (kind is None or r["kind"] == kind)
                and (qid is None or r["id"] == qid)]

    conds = [c for c in "ABC" if pick(c)]

    def row(label, kind=None, qid=None):
        runs = {c: pick(c, kind=kind, qid=qid) for c in conds}
        m = lambda c, k: med([r["metrics"][k] for r in runs[c]])
        cells = [f"{m(c, 'input_tokens'):,.0f}" for c in conds]
        if "A" in conds and "B" in conds:
            cells.append(f"{m('A', 'input_tokens') / m('B', 'input_tokens'):.1f}×"
                         if m("B", "input_tokens") else "–")
        cells += [f"${m(c, 'cost_usd'):.3f}" for c in conds]
        cells += [f"{m(c, 'turns'):g}" for c in conds]
        cells += [f"{med([r['score'] for r in runs[c]]):.0%}" for c in conds]
        return f"| {label} | " + " | ".join(cells) + " |"

    cols = ([f"Input tokens {c}" for c in conds]
            + (["A ÷ B"] if "A" in conds and "B" in conds else [])
            + [f"Cost {c}" for c in conds] + [f"Turns {c}" for c in conds]
            + [f"Facts {c}" for c in conds])
    head = "| | " + " | ".join(cols) + " |\n|---|" + "--:|" * len(cols)
    kinds = ["lookup", "cross-cutting", "decision"]
    lines = [
        f"# Benchmark results — {fx['name']} · {args.model}",
        "",
        "Generated by `python3 bench/run.py report`. Do not edit by hand.",
        "",
        f"- Fixture: {fx['name']}, commit `{fx['commit']}`",
        f"- Model: `{args.model}` · Claude Code: {', '.join(sorted({r['claude'] for r in recs}))}",
        f"- Dates: {min(r['date'] for r in recs)} to {max(r['date'] for r in recs)}",
        f"- Runs: {len(recs)} (repetitions per question and condition: "
        f"{max(r['rep'] for r in recs)})",
        "- A = plain question, no wiki. B = `wiki query <question>` with the wiki snapshot.",
        "  C = plain question with no tools and no repository: what the model knows by itself.",
        "- Every figure is the median over runs. Input tokens include cache reads and writes.",
        "  Facts = share of the expected facts the answer contains.",
        "",
        "## By kind of question",
        "",
        head,
    ]
    lines += [row(k, kind=k) for k in kinds if any(pick(c, kind=k) for c in conds)]
    lines += [row("**all**"), "", "## By question", "", head]
    lines += [row(f"`{q['id']}`", qid=q["id"]) for q in qs
              if any(pick(c, qid=q["id"]) for c in conds)]

    build = [load_json(p) for p in sorted(f.build_dir(args.model).glob("*.json"))]
    if build:
        bcost = sum(b["metrics"]["cost_usd"] for b in build)
        btok = sum(b["metrics"]["input_tokens"] for b in build)
        lines += ["", "## One-time cost of the wiki", "",
                  "| Step | Input tokens | Output tokens | Cost |", "|---|--:|--:|--:|"]
        lines += [f"| {b['step']} | {b['metrics']['input_tokens']:,} | "
                  f"{b['metrics']['output_tokens']:,} | ${b['metrics']['cost_usd']:.2f} |"
                  for b in build]
        lines.append(f"| **total** | {btok:,} | | ${bcost:.2f} |")
        if f.wiki_from:
            lines.append(f"\nThe wiki is the one built for {f.wiki_from}, plus the pages in "
                         f"`wiki-overlay/`, written by hand.")
        saving = med([r["metrics"]["cost_usd"] for r in pick("A")]) - \
            med([r["metrics"]["cost_usd"] for r in pick("B")])
        lines.append("")
        if saving > 0:
            lines.append(f"Break-even: the wiki pays for its setup and bootstrap after about "
                         f"**{bcost / saving:.0f} questions** like these "
                         f"(median saving ${saving:.3f} per question).")
        else:
            lines.append("No break-even: on these questions the wiki did not save cost.")
    out = base / "RESULTS.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {out.relative_to(REPO)}")


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--fixture", default=DEFAULT_FIXTURE,
                   help="a folder name in bench/fixtures/")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--budget", type=float, default=None,
                   help="max USD per Claude session (--max-budget-usd)")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build-wiki", help="run setup, bootstrap and ingest on the fixture")
    r = sub.add_parser("run", help="ask the questions in conditions A, B and C")
    r.add_argument("--reps", type=int, default=3)
    r.add_argument("--only", help="comma-separated question ids")
    r.add_argument("--conds", default="A,B,C")
    r.add_argument("--force", action="store_true", help="rerun existing results")
    sub.add_parser("report", help="write RESULTS.md from the saved runs")
    args = p.parse_args()
    {"build-wiki": cmd_build_wiki, "run": cmd_run, "report": cmd_report}[args.cmd](args)


if __name__ == "__main__":
    main()
