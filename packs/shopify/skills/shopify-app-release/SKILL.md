---
name: shopify-app-release
description: Release a Shopify app — config/definitions via shopify app deploy per environment and code via the hosting pipeline — with a preflight that stops on drift or placeholders. Use when I say "release the app", "deploy to prod", "ship the CMS".
---

# Shopify app release

Two different things ship: **app config** (TOML: scopes, webhooks, metaobject
definitions) via `shopify app deploy --config <env>`, and **app code** via
the hosting pipeline (Docker image, platform build). Know which you are doing.

## Steps
1. Read the repo's deployment doc and release script.
2. Preflight (the release script should do this; if not, do it and propose
   adding it): correct config selected; no placeholder values; `client_id`
   set; metaobject definitions identical across TOMLs; clean tree; gates green.
3. Show me the plan: which configs to deploy, in which order, scope changes
   (merchants will re-consent), code deploy steps, and the smoke test.
4. **Wait for my go-ahead.** Then run config deploys one environment at a
   time, dev before production.
5. Smoke on the target store: open the app (re-auth if scopes changed), create
   or edit one entry, publish, read it through the consumer path (Storefront).
6. Record the release, dated, on the project page in the brain.

## Mistakes to avoid
- Deploying from the dev config to production: `shopify app dev` rewrites dev URLs.
