---
trigger: model_decision
description: "Validate everything before the first step that cannot be undone"
---

# Validate everything before the first step that cannot be undone

Uploads, submissions, deploys, payments, deletes and messages cannot be taken
back. A check that runs after them is a post-mortem.

## The rule
1. Order every pipeline as: build → verify the artifact → irreversible step.
2. Verify the artifact itself (unzip, parse, diff), not the intent of the
   build script.
3. Scripts that deploy or submit have a preflight that refuses to continue on
   placeholders, missing ids, config drift between environments, or a dirty tree.
4. Agents ask before any irreversible step (see AGENTS.md).

## Verification recipe
For each release/deploy script: name the preflight step and the check that runs
between build and upload; break one input and confirm it stops.
