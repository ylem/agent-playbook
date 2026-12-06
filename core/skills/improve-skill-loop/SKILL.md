---
name: improve-skill-loop
description: Let an agent improve one skill file against its eval, unattended — one small change at a time, keep it only if the pass rate rises. Use when I say "improve this skill overnight", "run the improve loop", "autoresearch this skill".
---

# Improve-skill loop

Narrow on purpose: **one file** to edit (the SKILL.md), **one number** to
raise (pass rate), **one change** per round. Start it before leaving; read
the log in the morning.

## Prompt (fill in the paths)
Your job is to improve `<skill path>/SKILL.md`. That is the only file you may
edit. Never touch the cases, the held-out cases or the grader.
Repeat up to 20 times:
1. Run the eval and record the pass rate.
2. Read the failures and pick the most common one.
3. Make one small change to the skill that should fix it.
4. Run the eval again. If the pass rate went up, commit the change. If not, undo it.
5. Add a line to `evals/<skill>/log.md`: what you tried, before → after.
Stop early at 95%. Then run the held-out cases once and report the result.

## Guardrails
- Work on a branch/worktree; commit locally only. No push.
- If the agent can edit cases or grader it will make the test easier instead of
  the skill better: lock them (read-only, or a check in the runner that their
  hash is unchanged — `run_eval.py` records it).
- Held-out score is the truth. A big gap between tuned and held-out = overfitting.
