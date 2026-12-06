# evals/ — testing the agent, not just the code

An eval is a job where you already know what great looks like. Run it, score
it, change **one** thing, run it again, keep the change only if the score rose.
Code tests (analyze, unit, mutation) check the code; evals check the agent
doing a job.

## Where things live
- **Method, template, runner:** here, in the kit.
- **Cases:** in the project repo (`<repo>/evals/<skill>/`). Cases hold real
  work, often company code or data; they never come into the kit.

## The method (build-eval, run-eval, improve-skill-loop skills)
1. **Read ~30 past runs first.** Pass/fail + one line each. The 4–5 repeating
   failures are what the grader must catch. Most important step.
2. **~20 real cases**, each `input.md` / `great.md` / `notes.md` (+ optional
   `check.sh`). **A third hard**, including past failures.
3. **5 held-out cases** in `held-out/`, never looked at while tuning.
4. **Grader:** scripts for the mechanical (length, facts, compiles, tests);
   a judge prompt with 3–6 PASS/FAIL questions for the rest. No 1–5 scales.
5. **Judge on a different vendor's model** than the worker.
6. **Calibrate** the judge on 10 hand-graded results until you mostly agree.
7. **3 runs per case**; report the spread. Flaky = its own problem.
8. **Record time and cost** beside every score.
9. **Pairwise** for writing/design: give the judge old vs new output unlabelled,
   ask which is better and why.
10. **Lock** cases and grader while improving; the runner records their hash
    and warns if it changed since the last run.
11. **Ablate** steps (run with a step off) to find what to delete.
12. New model out? Rerun and see for yourself.

## Layout of one eval
```
evals/<skill>/
  eval.json        worker + judge commands, runs, skill path
  grader.md        PASS/FAIL questions from observed failures
  cases/<date-slug>/{input.md, great.md, notes.md, check.sh?}
  held-out/<date-slug>/…
  results/YYYY-MM-DD.md   (raw outputs in results/raw/, gitignored)
  log.md           one line per change tried: what, before → after
```
Start from `_template/`. Run with `runner/run_eval.py` (see `runner/README.md`).
