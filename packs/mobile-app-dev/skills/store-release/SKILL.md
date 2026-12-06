---
name: store-release
description: Prepare and run an app store release for one variant — version bump, build, artifact verification, internal testing (TestFlight / Play internal), then store submission only after my go-ahead. Use when I say "release <variant>", "ship to TestFlight", "push to Play", or "prepare the store build".
---

# Store release (one variant)

Done looks like: a verified build on internal testing, a release checklist
with every gate ticked, and the store submission waiting for my explicit "go".

## Steps
1. Read the repo's release docs and versioning files. Confirm variant, env,
   version and build number with me if anything is ambiguous.
2. Gates: the repo's quick-check gates green on the release commit; the last
   scheduled end-to-end run for this variant green (don't release over red).
3. iOS: run the `app-store-reviewer` agent (live guidelines) and resolve findings.
4. Build in CI (not locally) with the variant's own signing identity.
5. Verify the artifact before any upload: right variant config only, release
   config protections applied, profiles/devices consistent, version correct.
6. Upload to internal testing. Smoke on a device: fresh install, launch, sign
   in, add to basket/checkout path, deep link, push.
7. **Stop. Ask me** before submitting for review or promoting to production.
8. After release: tag, release notes, update the project page in the brain.

## Mistakes to avoid
- Treating a fallback path in the smoke test as success (check the primary path ran).
