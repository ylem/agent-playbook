---
name: contract-change
description: Make a change to a contract shared by two repos (an API, a JSON payload, a schema, an event) safely — update producer, consumer, fixtures and docs together. Use when I say "add a field to the contract", "change the payload", "this affects the app too", or when a change touches data another repo reads.
---

# Contract change across repos

A producer repo can change a payload and every test in it stays green while
the consumer breaks. The fix is to treat the contract as its own artifact with
fixtures both sides test against.

Done looks like: producer change + consumer check + shared fixture updated +
contract doc updated, and a note on each project page in the brain.

## Steps
1. Find both sides: the brain's project pages list "Linked projects".
2. Classify the change: **additive** (new optional field — safe), **tightening**
   (optional → required, type narrowed — breaks old consumers), **removal/rename**
   (breaks). Tightening and removal need a version or a migration plan; ask me.
3. Update the contract doc (the one the consumer team reads) and the shared
   fixture (a real, captured payload — not a hand-written one).
4. Producer: test that it emits the fixture's shape.
5. Consumer: test that it parses the fixture, and that it ignores unknown
   fields and survives missing optional ones.
6. Order of release: consumer tolerant first, producer second. Say which
   already-installed clients (old app versions) will see the new data.
7. Record the change, dated, on both project pages.

## Mistakes to avoid
- Declaring a field optional on the consumer side for a value always sent:
  if the producer ever tightens it, every old client breaks.
