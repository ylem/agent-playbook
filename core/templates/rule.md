---
trigger: model_decision
description: "<One line: the invariant>"
paths: []
---

# <The invariant, as a sentence>

Why it matters, in two or three sentences: what fails, and why nothing
reports it.

## The rule

1. Do / don't, specific enough to check.

```text
❌ the shape that went wrong
✅ the shape that is right
```

## Counter-example — the cost (YYYY-MM-DD)

What actually happened, how long it went unnoticed, how it was found.

## Verification recipe

```bash
# the command or test that proves compliance
```

Red/green (verified YYYY-MM-DD): revert X → test Y fails with "…".
