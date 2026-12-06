---
name: run-eval
description: Run an eval — every case 3 times, grade with a different model, write a scores table, name the three worst cases and one change to the skill. Use when I say "run the eval", "score the skill", "did that change help", or after a new model comes out.
---

# Run an eval

Runner: `core/evals/runner/run_eval.py` (config in the eval's `eval.json`).
Done looks like: `evals/<skill>/results/YYYY-MM-DD.md` with the pass rate,
the spread across 3 runs, time (and cost if the CLI reports it), the three
worst cases with why each failed, and one suggested change to the skill.

## Steps
1. `python3 <kit>/core/evals/runner/run_eval.py evals/<skill> --dry-run` —
   check the commands it will run.
2. Run it: `… run_eval.py evals/<skill> --runs 3`.
3. Read the table. A case that passes once and fails once is flaky: report it
   separately; an average hides it.
4. Note cost and time next to the score. A small gain that doubles the cost
   may not be worth keeping.
5. Write the three worst cases and one change that would fix the most failures.
6. Every few weeks (not while tuning): `--held-out` to check the skill got
   better at the job, not just at the 20 examples.
7. Ablation: to see if a step earns its place, run with it removed and compare.

## Mistakes to avoid
- Comparing runs made with different graders or case sets. Change one thing at a time.
