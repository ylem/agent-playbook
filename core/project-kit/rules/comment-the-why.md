---
trigger: model_decision
description: "Comment the why the code can't say; never narrate the what"
---

# Comment the why the code can't say; never narrate the what

A comment adds something only when it says what the code cannot: why this and
not the obvious alternative, a trap, a vendor quirk, an invariant no type
expresses. Everything else is noise that goes stale without breaking anything.

## The rule
1. Default to no comment. Rename, extract or type first.
2. Never restate the code, repeat an interface doc on every override, tell
   history ("was X before", dates — that is the commit message), or cite a
   rules file.
3. Evidence (a dated live observation) goes in the test or fixture that pins it.
4. A ticket number only for a genuinely tricky case whose ticket holds the
   detail; ask for it rather than guessing.
5. Lines you touch lose their stale comments; don't sweep untouched files.

```text
❌ // Returns the user's name.        ❌ // Fixed 2026-10-21, see rules/x.md
✅ // Not cancel(): the login pop also completes on success.
```

## Verification recipe
```bash
git diff -U0 | grep -E '^\+\s*(//|///|#|/\*)'   # each added comment must pass rule 1–4
```
