#!/usr/bin/env python3
"""Run an eval: every case N times, mechanical checks + a judge, scores table.

Usage:
  run_eval.py <eval_dir> [--runs N] [--held-out] [--cases a,b] [--dry-run]

<eval_dir> holds eval.json, grader.md, cases/ and held-out/. Commands in
eval.json are shell strings; {prompt_file}, {case_dir} and {out_file} are
substituted. The worker's stdout is the output; the judge's stdout must
contain lines like "1. PASS — reason". Writes results/YYYY-MM-DD.md and raw
outputs under results/raw/.
"""
import argparse
import datetime as dt
import hashlib
import json
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path

VERDICT = re.compile(r"^\s*(?:\*\*)?(\d+)[.)]?\s*(?:\*\*)?\s*[:\-–—]?\s*(PASS|FAIL)\b", re.I | re.M)


def tree_hash(paths):
    h = hashlib.sha256()
    for root in paths:
        if not root.exists():
            continue
        files = [root] if root.is_file() else sorted(p for p in root.rglob("*") if p.is_file())
        for f in files:
            h.update(str(f.relative_to(root.parent)).encode())
            h.update(f.read_bytes())
    return h.hexdigest()[:16]


def fill(cmd, **kw):
    for k, v in kw.items():
        cmd = cmd.replace("{" + k + "}", shlex.quote(str(v)))
    return cmd


def run(cmd, timeout):
    start = time.time()
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout, p.stderr, time.time() - start
    except subprocess.TimeoutExpired:
        return 124, "", f"timeout after {timeout}s", time.time() - start


def read(p):
    return p.read_text() if p.exists() else ""


def worker_prompt(skill_text, case):
    return (
        "Use the skill below to do the job described in the input. "
        "Reply with the finished output only.\n\n"
        f"<skill>\n{skill_text}\n</skill>\n\n<input>\n{read(case / 'input.md')}\n</input>\n"
    )


def judge_prompt(grader, case, output):
    return (
        f"{grader}\n\n<input>\n{read(case / 'input.md')}\n</input>\n\n"
        f"<output>\n{output}\n</output>\n\n<great_example>\n{read(case / 'great.md')}\n</great_example>\n"
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("eval_dir", type=Path)
    ap.add_argument("--runs", type=int)
    ap.add_argument("--held-out", action="store_true")
    ap.add_argument("--cases", help="comma-separated case folder names")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    ev = a.eval_dir.resolve()
    cfg = json.loads((ev / "eval.json").read_text())
    runs = a.runs or cfg.get("runs", 3)
    grader = read(ev / "grader.md")
    skill_path = (ev / cfg["skill"]).resolve()
    skill_text = read(skill_path)
    if not skill_text:
        sys.exit(f"skill not found: {skill_path}")
    case_root = ev / ("held-out" if a.held_out else "cases")
    cases = sorted(p for p in case_root.iterdir() if p.is_dir()) if case_root.exists() else []
    if a.cases:
        want = set(a.cases.split(","))
        cases = [c for c in cases if c.name in want]
    if not cases:
        sys.exit(f"no cases in {case_root}")

    locked = tree_hash([ev / "cases", ev / "held-out", ev / "grader.md"])
    today = dt.date.today().isoformat()
    raw_root = ev / "results" / "raw" / today
    cost_re = re.compile(cfg["cost_regex"]) if cfg.get("cost_regex") else None

    if a.dry_run:
        c = cases[0]
        print(f"skill: {skill_path}\ncases: {len(cases)} x {runs} runs ({case_root.name})\nlock hash: {locked}")
        print("worker:", fill(cfg["worker"]["cmd"], prompt_file="<prompt>", case_dir=c, out_file="<out>"))
        print("judge: ", fill(cfg["judge"]["cmd"], prompt_file="<prompt>", case_dir=c, out_file="<out>"))
        print("\n--- worker prompt for", c.name, "---\n" + worker_prompt(skill_text, c)[:1500])
        return

    rows, total_time, total_cost = [], 0.0, 0.0
    for case in cases:
        results = []
        for k in range(1, runs + 1):
            out_dir = raw_root / case.name / f"run-{k}"
            out_dir.mkdir(parents=True, exist_ok=True)
            pf, of = out_dir / "worker_prompt.md", out_dir / "output.md"
            pf.write_text(worker_prompt(skill_text, case))
            code, out, err, secs = run(fill(cfg["worker"]["cmd"], prompt_file=pf, case_dir=case, out_file=of),
                                       cfg["worker"].get("timeout_s", 900))
            of.write_text(out)
            total_time += secs
            if cost_re and (m := cost_re.search(out + err)):
                total_cost += float(m.group(1))
            checks = {}
            if code != 0:
                checks["worker_exit"] = False
            if (case / "check.sh").exists():
                cp = subprocess.run(["bash", str(case / "check.sh")], capture_output=True, text=True,
                                    env={"OUTPUT_FILE": str(of), "CASE_DIR": str(case), "PATH": "/usr/bin:/bin:/usr/local/bin"})
                checks["check.sh"] = cp.returncode == 0
            jpf = out_dir / "judge_prompt.md"
            jpf.write_text(judge_prompt(grader, case, out))
            jcode, jout, jerr, jsecs = run(fill(cfg["judge"]["cmd"], prompt_file=jpf, case_dir=case, out_file=of),
                                           cfg["judge"].get("timeout_s", 300))
            (out_dir / "judge.md").write_text(jout + ("\n[stderr]\n" + jerr if jerr else ""))
            total_time += jsecs
            verdicts = {f"q{n}": v.upper() == "PASS" for n, v in VERDICT.findall(jout)}
            if not verdicts:
                checks["judge_parse"] = False
            checks.update(verdicts)
            passed = sum(checks.values())
            results.append((passed, len(checks), [n for n, ok in checks.items() if not ok]))
        rows.append((case.name, results))
        print(f"{case.name}: " + " ".join(f"{p}/{t}" for p, t, _ in results), flush=True)

    all_checks = [r for _, rs in rows for r in rs]
    rate = 100.0 * sum(p for p, _, _ in all_checks) / max(1, sum(t for _, t, _ in all_checks))
    case_pass = [(name, [p == t for p, t, _ in rs]) for name, rs in rows]
    flaky = [n for n, oks in case_pass if any(oks) and not all(oks)]
    worst = sorted(rows, key=lambda r: sum(p / max(1, t) for p, t, _ in r[1]))[:3]

    prev = sorted((ev / "results").glob("*.md"))
    note = ""
    if prev:
        m = re.search(r"lock hash: `(\w+)`", read(prev[-1]))
        if m and m.group(1) != locked:
            note = "\n> ⚠️ Cases or grader changed since the last run: scores are not comparable.\n"
    out = ev / "results" / f"{today}.md"
    n = 2
    while out.exists():
        out, n = ev / "results" / f"{today}-{n}.md", n + 1
    lines = [f"# {cfg.get('name', ev.name)} — {today}{' (held-out)' if a.held_out else ''}", note,
             f"- Pass rate (checks): **{rate:.1f}%**",
             f"- Cases fully passing on every run: {sum(all(o) for _, o in case_pass)}/{len(case_pass)}",
             f"- Flaky (pass on some runs only): {', '.join(flaky) or 'none'}",
             f"- Runs per case: {runs} · time: {total_time / 60:.1f} min · cost: "
             + (f"${total_cost:.2f}" if cost_re else "not reported"),
             f"- Skill: `{skill_path.name}` · lock hash: `{locked}`", "",
             "| Case | " + " | ".join(f"Run {i}" for i in range(1, runs + 1)) + " | Failed checks |",
             "| --- |" + " --- |" * runs + " --- |"]
    for name, rs in rows:
        fails = sorted({f for _, _, fs in rs for f in fs})
        lines.append(f"| {name} | " + " | ".join(f"{p}/{t}" for p, t, _ in rs) + f" | {', '.join(fails)} |")
    lines += ["", "## Three worst cases", *[f"- {n} — see results/raw/{today}/{n}/" for n, _ in worst],
              "", "## Suggested change", "_Fill in: one change to the skill that would fix the most failures._"]
    out.write_text("\n".join(lines) + "\n")
    print(f"\npass rate {rate:.1f}% → {out}")


if __name__ == "__main__":
    main()
