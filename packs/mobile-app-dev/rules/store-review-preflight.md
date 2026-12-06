---
trigger: model_decision
description: "Every iOS submission gets an App Store Review pre-flight against the current guidelines, read live"
---

# Every iOS submission gets a review pre-flight against the live guidelines

Apple's App Store Review Guidelines change, and a rejection costs days.
Common causes are knowable in advance: tracking before ATT consent (including
in-app web views of your own site), login and account-deletion rules, payments,
privacy manifests and purpose strings, metadata.

## The rule
1. Before each submission run the `app-store-reviewer` agent for that variant.
   It fetches https://developer.apple.com/app-store/review/guidelines/ live,
   every run; never from memory.
2. Flag anything that risks rejection, with the guideline number and the
   `file:line` or screen.
3. "Ask App Not to Track" applies to everything inside the app, including
   your own website in an in-app web view.
4. After a rejection: capture the reviewer's exact text, fix, and add the
   lesson as a rule (`lesson-to-rule`).

## Verification recipe
The pre-flight report for the build being submitted is attached to the
release ticket, dated, with every finding resolved or explicitly accepted.
