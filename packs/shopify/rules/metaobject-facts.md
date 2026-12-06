---
trigger: model_decision
description: "How Shopify metaobjects really behave: string values, two-state publishing, TOML-declared definitions"
---

# Metaobjects: how they really behave (verified 2026-08)

1. **Definitions are declared in the app TOML** (`[metaobjects.app.<name>]`) and
   released with `shopify app deploy`. Don't create definitions at runtime.
   (Owner types the TOML may not support, e.g. a MARKET metafield definition,
   are ensured idempotently at runtime: `TAKEN` = already exists = OK.)
2. **Every field value is a string.** References are GID strings; lists are
   JSON array strings (`"[\"gid://shopify/Product/1\"]"`).
3. **Publishable = only DRAFT and ACTIVE.** Edits to an ACTIVE entry are live
   immediately; there is no "published version + draft edits". Storefront reads
   ACTIVE only. Preview drafts from Admin data.
4. **Storefront needs the full type name** (`app--<app id>--<type>`); Admin
   accepts the `$app:<type>` shorthand. The app id differs per app (dev vs prod).
5. **Market-scoped translations**: `capabilities.translatable = true`;
   translatable keys are bare field names; register with the shop's default
   locale + `marketId`; Storefront `@inContext(country: XX)` returns the override.
   Nested references' translations: verify per case.
6. List order is the order: a `list.metaobject_reference` needs no sort field.

## Verification recipe
A POC script per fact against a dev store, kept in the repo (`scripts/`), and
the date it last passed.
