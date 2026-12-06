---
name: lesson-to-rule
description: Capture a repeatable mistake as a rule file with a do/don't example, a dated counter-example and a verification recipe, in the same change as the fix. Use when I say "make this a rule", "capture the lesson", "so this never happens again", or after fixing a bug whose cause could recur.
---

# Lesson → rule

A bug fixed without its lesson captured is half-fixed. Applies when the root
cause is a **repeatable mistake**: wrong layer, shared value that should be
per-variant, a footgun API, a misleading convention, a silent fallback.

Done looks like: a new or extended rule in the repo's rules folder
(`.claude/rules/<invariant-as-slug>.md`), written with `core/templates/rule.md`,
in the same PR as the fix.

## Steps
1. Fix it and verify **mechanically** (test, artifact check, exact assertion).
2. Search existing rules first; extend the one that should have caught it
   rather than adding a near-duplicate.
3. Write the rule: the invariant as a sentence; ✅/❌ example; the dated
   counter-example (what happened, how long unnoticed, how found); the
   verification recipe (command or test).
4. Prove the guard: revert the fix, watch the test fail, restore it. Record
   "Red/green (verified YYYY-MM-DD)". A guard never seen failing is not a guard.
5. If the repo shares rules with other agents (an `.agents/` copy or a sync
   script), run it so every agent gets the rule.
6. If the lesson is general (not about this repo), propose a pattern version
   for the kit's pack or core, with the employer details removed.

## Mistakes to avoid
- Writing a rule without a verification recipe: nobody can tell if it holds.
- A sweep that fails on day one gets deleted: baseline existing violations as
  a shrink-only list instead.
