---
name: add-test-harness
description: Add a first test setup to a JS/TS repo that has none — runner, one pure-logic test, one route/loader test with mocked platform calls, wired into the gates. Use when I say "add tests", "this repo has no tests", "set up testing".
---

# Add a test harness

Done looks like: `npm test` runs in CI and locally; 3–5 real tests on the
riskiest pure logic; a pattern file showing how to test a server
loader/action with the platform API mocked.

## Steps
1. Pick the runner the stack already favours (Vitest for Vite projects); no
   new framework without a reason.
2. Start where bugs are cheapest to catch: pure functions (validation,
   serialisation, mapping). Exact assertions; both branches; boundaries.
3. One loader/action test: mock the platform client (e.g. admin GraphQL) with
   a **captured** response, including a `userErrors` case.
4. Contract tests if the repo produces data another repo reads: serialise a
   stored entry → exactly the shared fixture.
5. Add `test` to package.json and to the gates (AGENTS.md, CI, orchestrator).
6. Prove each test: break the code, see it fail, restore.

## Mistakes to avoid
- Snapshot-everything tests that pass whatever the output is.
