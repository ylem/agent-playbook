---
trigger: model_decision
description: "Shopify GraphQL is written from the live schema and docs (dev MCP / AI toolkit), never from memory"
---

# Shopify GraphQL comes from the live schema and docs, never from memory

Field names, required arguments and deprecations change every quarter, and a
plausible query compiles in your head. Shopify's own tools answer from the
current schema.

## The rule
1. Use the Shopify dev MCP (`project-kit/mcp.json`) or the Shopify AI Toolkit
   to look up fields, mutations and scopes before writing an operation.
2. Validate every operation against the pinned schema with codegen
   (`graphql-codegen`, `build_runner`, …) in the gates.
3. Every mutation checks `userErrors`; an empty `data` with `userErrors` is a
   failure, not "nothing to do".
4. Variables for values you always send are declared non-null: a server
   tightening optional → required then cannot break installed clients.

## Verification recipe
Codegen passes against the pinned schema; a test feeds a captured
`userErrors` response and asserts the failure is surfaced.
