# Eval template: crash → fix

Copy into `<repo>/evals/crash-autofix/` (cases contain repo code, so they stay there).

## Cases (~20 past crashes you already fixed; a third hard)
```
cases/<date>-<short-signature>/
  input.md    stack trace, app/variant, version, event count, device spread
  great.md    the merged fix: root cause in 2 lines + the diff summary + PR link
  notes.md    why hard (vendor frame on top, legacy app id, race, env error)
  check.sh    optional: apply the agent's patch in a scratch worktree; analyze + tests pass
```
Hard cases to include: a legacy-app crash (correct answer: not ours), a
network-weather crash (correct answer: demote to non-fatal), one already fixed
on the main branch (correct answer: no new code), a crash whose top frame is a
vendor SDK but whose cause is ours.

Grader: `grader.md` here. Judge on a different vendor's model.
