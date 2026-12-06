---
trigger: model_decision
description: "Dev and production are separate Shopify apps with separate TOMLs whose metaobject definitions are kept identical by a check"
---

# Dev and production are separate apps; their definitions are kept identical by a check

`shopify app dev` rewrites the app's URLs. Sharing one app between dev and
production points merchants at a laptop tunnel. Separate apps mean separate
TOMLs, and hand-synced TOMLs drift.

## The rule
1. One Shopify app per environment (and per merchant org if needed), each with
   its own `shopify.app.<env>.toml`.
2. Metaobject definitions are identical across all TOMLs; `check-toml-sync.mjs`
   (this pack) runs in the gates and in the release preflight.
3. Anything the app writes must exist in every TOML's definitions (the editor
   sends every field on save; a missing definition fails with `userErrors`).
4. A definition change means `shopify app deploy` **per app**; list them in
   the change and tick them off.
5. Release script preflight: no placeholders, a `client_id`, definitions in
   sync, the right config selected.

## Verification recipe
```bash
node packs/shopify/project-kit/check-toml-sync.mjs   # from the app repo root (or its copy in scripts/)
```
Red/green (verified 2026-12-06 on a copy of a real 4-TOML app): delete one field
line from one TOML → exit 1, naming the file, table and field; restored → exit 0.
