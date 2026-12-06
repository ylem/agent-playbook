---
name: build-eval
description: Build an eval for one skill or agent job — read past sessions, collect about 20 real cases (a third hard), hold back 5, write a pass/fail grader. Use when I say "build an eval", "make a test for this skill", "how do we know this skill works".
---

# Build an eval

Method: `core/evals/README.md`. Template: `core/evals/_template/`.
Done looks like: `<repo>/evals/<skill>/` with `eval.json`, `grader.md`,
`cases/` (~20), `held-out/` (5), `log.md`, and a first baseline from `run-eval`.
Cases with company code or data live in the project repo, never in the kit.

## Steps
1. **Read before writing tests.** Open the last ~30 runs of this job (session
   logs, PRs, outputs). Mark each pass/fail with one line on what went wrong.
   The 4–5 failures that repeat are what the grader must catch.
2. **Collect ~20 real cases** from work already done. Each case folder:
   `input.md` (what was asked + files needed), `great.md` (what was actually
   shipped/sent), `notes.md` (why it's good; what makes it hard).
3. **At least a third hard**, including cases the agent got wrong before.
   All-easy cases pass everything and teach nothing.
4. **Hold back 5** in `held-out/`; never look at them while tuning.
5. **Grader:** scripts for anything mechanical (`check.sh` per case: length,
   required facts, compiles, tests pass); a judge prompt for the rest with
   3–6 PASS/FAIL questions, each from a failure seen in step 1. No 1–5 scales.
   End with "Be strict. If you're unsure, it's a FAIL."
6. **Judge on a different vendor's model** than the worker.
7. **Calibrate:** grade 10 results by hand, compare with the judge, rewrite
   the rubric until you mostly agree. Record agreement in `log.md`.
8. Run the baseline with `run-eval`.

## Mistakes to avoid
- Writing the grader from imagination instead of from observed failures.
