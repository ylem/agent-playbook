---
trigger: model_decision
description: "State holders survive async: re-check liveness after every await, keep last-good data in error states, never use a cached State or context later"
---

# State holders survive async gaps

Between an `await` and the next line, the screen can close, the shopper can
navigate away, or another request can win. Code that assumes nothing changed
crashes in release builds or silently blanks UI elsewhere. (Examples are
Flutter/BLoC; the same holds for any UI framework.)

## The rule
1. After every `await`, check the holder is still alive before emitting
   (`if (isClosed) return;` in a Cubit; `mounted` in a State).
2. Never cache a `NavigatorState`, `State` or `BuildContext` and use it after
   an await or a pop. Resolve dependencies while the context is known live;
   resolve navigators at use time and check `mounted`.
3. An error state carries the last good data. Derived UI elsewhere (badges,
   counts) reads it from the error state too, so a failed mutation never wipes
   a value it did not touch.
4. A state that waits on something has an exit for success, failure **and
   abandonment** (the user backs out; often no event exists for it).
5. A handler that sets a busy state wraps the rest in try/catch and ends in a
   terminal failure state (not a silent reset), recording a non-fatal.

```dart
// ❌ throws "Cannot emit after close" when the page is left mid-request
final r = await load(); emit(Loaded(r));
// ✅
final r = await load(); if (isClosed) return; emit(Loaded(r));
```

## Counter-example — the cost
A failed add-to-basket emitted a bare error state; the bottom-bar badge read
only the loaded state and vanished while the basket was untouched. Separately,
a sheet callback read a bloc from a context unmounted by the pop: a fatal crash
on a button tap.

## Verification recipe
Tests that close the holder while a `Completer` is pending, then complete it
(`expectLater(pending, completes)`); a failure-path test seeded with a loaded
state; a sweep for `emit(` after `await` without a liveness check.
