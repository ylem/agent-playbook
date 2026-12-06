---
trigger: model_decision
description: "Schema changes are migrations committed with the code, applied by the deploy, and safe for the old code still running"
---

# Database changes ship as migrations, safe for the code still running

## The rule
1. Every schema change is a migration file in the same change as the code
   (Prisma, Knex, …); never a manual change on a shared database.
2. The deploy applies migrations (`migrate deploy`), not `db push`.
3. Expand, then contract: add columns/tables first, switch code, remove old
   ones in a later release. Old instances run during a rolling deploy.
4. Local dev uses the same engine as production (a dev container), so
   behaviour matches.
5. Session/token tables survive app re-creation badly: document how to clear them.

## Verification recipe
A fresh database + `migrate deploy` + the app's smoke test passes in CI.
