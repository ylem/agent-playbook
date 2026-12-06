---
trigger: model_decision
description: "Pin one Shopify API version per surface, upgrade deliberately, and never trust a version string from memory"
---

# Pin one Shopify API version per surface; upgrade deliberately

Shopify ships a version every quarter and supports each for about a year. A
version string from memory may not exist yet, or may be past support.

## The rule
1. One pinned version per surface (Admin, Storefront, webhooks), in one place
   (config or a constant), read everywhere.
2. The version the SDK can actually use wins over the one you wanted: check the
   library's version enum before bumping config (an app library can lag the
   API by a quarter).
3. The schema used for codegen/validation matches the pinned version
   (e.g. `admin-YYYY-MM.schema.json`).
4. Upgrades are their own change: bump, regenerate types, run the contract
   checks, read the changelog for anything deprecated that you use.
5. Declarative app config marked `unstable` by the CLI: confirm a stable
   version before relying on it in production.

## Verification recipe
```bash
grep -rnE "20[0-9]{2}-(01|04|07|10)" --include='*.{js,ts,toml,dart,json}' . | grep -v node_modules
```
Every hit is the pinned constant or reads it.
