---
trigger: model_decision
description: "Clients consume a stable business JSON contract, not Shopify namespaces/keys/types, and both sides test against captured fixtures"
---

# Clients read a business contract, not Shopify's storage shape

If a mobile/web client parses metaobject namespaces, keys and string-encoded
values directly, every storage change is a client release. A producer can
change the shape with all its own tests green.

## The rule
1. Define a business JSON contract (versioned doc). The producer (app or
   backend) serialises to it from one registry; clients parse only it.
2. Shared fixtures: real captured payloads, used by the producer's tests (it
   emits this) and the consumer's tests (it parses this).
3. Consumers ignore unknown fields and survive missing optional ones.
4. Changes follow `core/skills/contract-change`: additive is safe; tightening
   or removal needs a version or a migration, consumer first.
5. Things that differ by backend are declared contract members, not assumptions.

## Verification recipe
Both repos run their side's fixture test; a fixture change without the
matching change in the other repo is flagged in review.
