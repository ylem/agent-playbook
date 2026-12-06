---
name: storefront-contract-check
description: Check that what the Storefront API actually returns matches the business contract the client expects — published entries only, the right type names and market context. Use when I say "check the contract", "does the app see it", "why doesn't the app show the content".
---

# Storefront contract check

Done looks like: for a given page/entry and market, the raw Storefront
response, the business JSON the client would build, and every mismatch with
the contract doc.

## Steps
1. Use the repo's read script if it has one (a Storefront read POC); else
   write a one-off query from the dev MCP docs.
2. Query with the **full** type name (`app--<app id>--<type>`) for that app
   (dev and prod ids differ) and the market context (`@inContext(country:)`).
3. Expect only ACTIVE entries. Missing content: is the page published? Are its
   referenced entries published? Is the handle the one the client builds?
4. Convert with the producer's serialiser (or the contract doc rules) and diff
   against the contract and the shared fixture.
5. Report mismatches with which side must change; propose a fixture update if
   the contract changed on purpose.

## Mistakes to avoid
- Testing with Admin data and concluding the client will see it: drafts are invisible to Storefront.
