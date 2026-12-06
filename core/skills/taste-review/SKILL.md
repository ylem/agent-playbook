---
name: taste-review
description: Review work against my taste file and return ship / fix / start over, quoting each line that misses the bar and naming the rule it breaks, without rewriting anything. Use when I say "review this against my taste", "editor review", "would I ship this", or as the last step before showing me agent output.
---

# Taste review

Done looks like: a verdict (**SHIP / FIX / START OVER**) and a list of
findings: quoted line or file:line → rule broken (from `BRAIN/taste.md`, the
repo's rules, or the brief's Avoid) → why it matters. Nothing rewritten.

## Steps
1. Read `BRAIN/taste.md`, the brief, and the repo's AGENTS.md/rules.
2. Prefer a different vendor's model than the one that produced the work:
   models go easy on their own output (`core/agents/cross-model-reviewer.md`).
3. Check, in order: does it meet "Done looks like"; does it pass "Check your
   work" (run it); does it break any Never / miss any Always; would I put my
   name on it.
4. For code: start from the diff, not whole files; flag tests that assert
   broad matchers, silent fallbacks, unexplained comments, scope creep.
5. Be strict: unsure = finding. Do not soften with praise.
6. When I reject something you passed, add the reason to taste.md's rejection log.

## Mistakes to avoid
- Rewriting the work: it hides what was wrong and teaches nothing.
