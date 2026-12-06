---
trigger: model_decision
description: "Done means lint, typecheck, build, codegen and tests pass locally, in the same order CI runs them"
---

# Done = the gates pass, in CI order

## The rule
1. The repo's gates are listed once (package.json scripts + AGENTS.md
   Commands) and run in the same order locally and in CI.
2. Codegen validates every GraphQL/SQL/schema operation against the pinned
   schema; generated files are regenerated, never hand-edited.
3. Repo-specific guards (config sync, registry checks) are gates too.
4. A repo with no tests is not "green": the first change that touches logic
   adds the harness (`skills/add-test-harness`).
5. "Untested on the real environment" is a status, recorded in the project
   page until a smoke test covers it.

## Verification recipe
```bash
npm run lint && npm run typecheck && npm run build && npm test
```
