---
trigger: model_decision
description: "Vendor and platform behaviour comes from live docs or a live response, never from memory"
---

# Vendor and platform behaviour comes from live docs or a live response, never from memory

APIs, schemas, versions and SDK behaviour change after any model's training
cutoff, and a confident wrong answer compiles. Tests written from the same
assumption agree with the code and disagree with production.

## The rule
1. Look it up: official docs (or the vendor's docs MCP), the committed schema,
   or one real request against a dev environment.
2. Pin what you observed, dated, in the test or fixture that depends on it
   (a captured response body, not a hand-written one).
3. When two backends/vendors may behave differently, make the difference an
   explicit, declared member of the contract, answered per implementation.
4. When docs and a live response disagree, the live response wins; record it.

## Counter-example — the cost
A login flow assumed one backend's cart behaviour for all backends; on the
other backend every guest item was added twice. Every test mocked the
assumption and stayed green for seven months; a tester found it by eye.

## Verification recipe
For each vendor integration touched: a fixture captured from a live response
exists, is dated, and a test fails if the parsing assumption is reverted.
