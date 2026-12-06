---
name: crash-autofix
description: Triage production crashes from the crash reporter (e.g. Firebase Crashlytics) for every app variant, fix the ones whose root cause is in this repo, open one PR, and note it on each crash issue. Use when I ask to "check the crashes", "fix the Crashlytics crashes", "triage crashes", or "what is crashing in production".
---

# Crash autofix (general version)

One run = one time window, one branch off the main development branch, one PR,
one report. A repo-specific version (app ids, version floors, scripts) lives in
the repo and wins over this one.

## Steps
1. **List the apps from build config** (google-services files, bundle ids),
   never hand-typed ids.
2. **Fetch issues** for the window; pin each app to its latest shipped
   version(s) first. Old native apps may report to the same app ids: filter by
   a per-variant **version floor** (first release of this codebase).
3. **Deduplicate** across variants and platforms by signature.
4. **Is it ours?** A vendor frame at the top does not mean it isn't ours: find
   the first frame or call site in this repo. Not ours → report only.
5. **Already fixed?** Check the main branch history and open PRs before writing code.
6. **Fix** each in-scope crash with a test that reproduces the failure path
   (red before, green after). Environmental errors (network weather) → demote
   to non-fatal instead of "fixing".
7. **One PR** off the development branch, listing each issue id with root cause.
8. **Ask before any outward step**: push, PR, note or close on the crash issue.
   Close an issue only after its PR has merged.
9. **Report**: fixed / not ours / already fixed / needs info, per issue.

## Before you finish
- [ ] Every fix has a test that failed before it.
- [ ] Repeatable cause → rule (`lesson-to-rule`).

## Mistakes to avoid
- Fixing a crash from a legacy app that shares the app id.
- Branching from a release branch.
