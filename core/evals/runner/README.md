# run_eval.py

```bash
python3 core/evals/runner/run_eval.py <repo>/evals/<skill> --dry-run   # show commands + first prompt
python3 core/evals/runner/run_eval.py <repo>/evals/<skill> --runs 3
python3 core/evals/runner/run_eval.py <repo>/evals/<skill> --held-out  # every few weeks only
python3 core/evals/runner/run_eval.py <repo>/evals/<skill> --cases 2026-10-17,2026-11-02
```

- **Worker** (`eval.json` → `worker.cmd`): gets a prompt file with the skill and
  the case's `input.md`; its stdout is the output. Default: `claude -p`.
- **Judge** (`judge.cmd`): gets `grader.md` + input + output + `great.md`; must
  print `1. PASS — reason` lines. Default: `codex exec` — a different vendor.
  Swap them when the worker is Codex.
- **check.sh** per case (optional): mechanical check, exit 0 = pass.
- Score = passed checks / all checks. A worker crash or an unparseable judge
  answer counts as a failed check, never as a pass.
- Lock hash covers `cases/`, `held-out/`, `grader.md`. A changed hash since
  the last result is flagged: scores across it are not comparable.
- Cost appears only if the CLI prints it and `cost_regex` matches.
- Python 3.10+, standard library only.
