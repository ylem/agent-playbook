---
name: deploy-runbook
description: Write or update a deploy runbook for a web app — environments, what ships how (code, config, infra, migrations), preflight, smoke test, rollback. Use when I say "write the deploy doc", "how do we deploy this", "runbook".
---

# Deploy runbook

Done looks like: `docs/deployment.md` (or the repo's existing doc) with, per
environment: what ships and by which path (code pipeline, platform config,
infra-as-code, migrations), who/what triggers it, the preflight, the smoke
test, the rollback, and known traps. Under two pages; link details.

## Steps
1. Read the infra code, CI workflows, Dockerfile and existing docs; don't
   invent steps. Mark anything you couldn't confirm.
2. One table: environment × artifact × path × trigger.
3. Preflight checklist and the script that enforces it (propose one if missing).
4. Smoke test: the smallest end-to-end path that proves it works for a user.
5. Rollback: exact commands, and what can't be rolled back (migrations, sent
   messages, platform config) — say how to recover instead.
6. Known traps from history (dated).
