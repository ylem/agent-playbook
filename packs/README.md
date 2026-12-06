# packs/ — add-ons per kind of project

A project uses `core/` plus any number of packs. Packs **add** rules, agents,
skills, eval templates and CI gates; they never change how briefs, the brain or
evals work.

| Pack | For | Real projects behind it |
| --- | --- | --- |
| [mobile-app-dev](mobile-app-dev/) | iOS/Android apps (Flutter-first): variants/brands, signing, store releases, crashes | a multi-brand Flutter commerce app and its crash-fix agent |
| [shopify](shopify/) | Anything talking to Shopify: storefront clients and embedded admin apps | that Flutter app and a Shopify embedded admin app |
| [web-app-dev](web-app-dev/) | JS/TS web apps and servers: gates, server/client boundary, deploys, adding tests | the Shopify admin app (Money8 next) |

## Pack layout (every folder optional except README)
```
packs/<name>/
  README.md        when to use it, what it adds, which repos use it
  rules/           .claude/rules files: invariant, ✅/❌, anonymised counter-example, verification
  agents/          .claude/agents files
  skills/<s>/      SKILL.md (+ examples, scripts)
  evals/           case templates and graders for this kind of work
  project-kit/     gates.yaml (orchestrator/CI gates), hooks, small scripts
```

Adopt: `scripts/adopt.sh <repo> --pack <name> [--pack <name>] [--apply]`.
New pack: `docs/writing-a-pack.md`. Only from real, repeated content.
