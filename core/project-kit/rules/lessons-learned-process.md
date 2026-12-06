---
trigger: model_decision
description: "Every repeatable bug becomes a rule, in the same change as the fix"
---

# Every repeatable bug becomes a rule, in the same change as the fix

A bug fixed without its lesson captured is half-fixed: the same mistake comes
back in the next feature. When a bug's root cause is a **repeatable mistake**
(wrong layer, shared value that should be per-variant, a footgun API, a
misleading convention, a silent fallback), the fixing change also:

1. **Verifies the fix mechanically** — a test, an artifact check, an exact
   assertion — not by inspection.
2. **Adds or extends a rule** in `.claude/rules/` with: the invariant as a
   ✅/❌ example; the dated counter-example (what went wrong, how long it went
   unnoticed, how it was found); a verification recipe (command or test).
3. **Proves the guard** with red/green: revert the fix, see the test fail,
   restore it. Write "Red/green (verified YYYY-MM-DD)" in the rule.
4. **Reaches every agent**: run `python3 scripts/agents/sync_agent_rules.py`.

A reviewer who sees a repeatable-mistake fix with no rule change asks where the
lesson is captured. A sweep that would fail on day one is written with a
shrink-only baseline of today's violations, or it gets deleted.

## Verification recipe
```bash
python3 scripts/agents/sync_agent_rules.py --check
```
