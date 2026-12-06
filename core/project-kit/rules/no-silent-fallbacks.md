---
trigger: model_decision
description: "A fallback that hides a failure is a bug: degraded paths are visible and recorded"
---

# A fallback that hides a failure is a bug: degraded paths are visible and recorded

A fallback that "still works" turns a hard failure into a quiet one. The
primary path can be broken for months while every check stays green, because
the degraded path looks like success.

## The rule
1. Every fallback logs or records a non-fatal with the reason, so someone can
   count how often the primary path fails.
2. A mapping from variant/environment/brand to a credential, artifact or
   identity enumerates every case and **fails** on the default. A catch-all
   default silently hands a new variant another one's identity.
3. Failure states keep the last good data (an error must not wipe a value
   the failure did not touch).
4. "Unknown" is not "no": a failed read is shown as a failed read, with retry.

```text
❌ default: useCredentialsOf("brand-a")       ❌ catch { return [] }  // silently empty
✅ default: fail("no mapping for $variant")   ✅ catch (e) { recordNonFatal(e); return lastGood }
```

## Counter-example — the cost
A native screen failed to present on every call on one platform; the code fell
back to a web view, so checkout "worked" and the native flow — with its
analytics — never ran. The only trace was one debug log line.

## Verification recipe
Search the diff for `catch`, `default:`, `?? ` and `|| ` on paths that pick a
credential or hide an error; each one either fails loudly or records why.
