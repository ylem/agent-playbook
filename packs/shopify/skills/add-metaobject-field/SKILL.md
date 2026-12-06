---
name: add-metaobject-field
description: Add a field or component type to a Shopify app's metaobject model end to end — every app TOML, the app's registry/validation/serialiser, the editor, the contract doc and fixtures, and the deploy list. Use when I say "add a field to the component", "new component type", "add <x> to the CMS".
---

# Add a metaobject field / component type

Done looks like: one change containing the TOML definitions (all apps), the
app code, tests, the contract doc + fixture, and a deploy checklist — plus a
note for the consumer repo (`core/skills/contract-change`).

## Steps
1. Read the repo's CLAUDE.md/AGENTS.md and the contract doc. Find the single
   registry the app uses for fields (editor, validation, serialisation).
2. Look up the field type and options in the live docs / dev MCP
   (`rules/graphql-from-docs.md`), including translatable/required behaviour.
3. Add the definition to **every** `shopify.app.*.toml`, identically.
4. Registry: field, validation, serialisation into the business JSON. Mark
   localizable fields. Existing entries without the field must still load.
5. Editor UI for the new field type if it's new (with dependent visibility if
   it depends on a toggle).
6. Contract: update the doc and capture a fixture with the new field.
7. Gates: lint/build/codegen + `check-toml-sync.mjs` + the repo's registry check.
8. Write the deploy list: `shopify app deploy` per app config, in order, and
   any scope re-consent. **Do not deploy** — ask me.
9. Consumer note: what the client must parse, and that it must tolerate the
   field missing (entries saved before the deploy).

## Mistakes to avoid
- Adding the field to the dev TOML only: saves fail on the other apps with `userErrors`.
