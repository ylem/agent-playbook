---
trigger: model_decision
description: "A failed image or asset load degrades silently, retries once in lists, and is never recorded as fatal"
---

# A failed network asset degrades silently and is never fatal

A dropped connection to a CDN is weather, not a bug. If an asset widget can
throw, or its error reaches the global async handler, the crash reporter
records a fatal crash on an app that is still running.

## The rule
1. Every network image/SVG has an error path that renders a blank or generic
   placeholder at the reserved size. No dialog, sheet or snackbar.
2. Use loaders that cannot throw (some SVG libraries leak load errors as
   unhandled async errors even with an error builder).
3. Thumbnail lists: throttle loads, decode at tile size, retry once with a
   fresh request, then record a **non-fatal** with the URL.
4. Environmental errors (connection reset, timeouts) are demoted to non-fatal
   in **both** global handlers (sync framework errors and unhandled async errors).

## Counter-example — the cost
A CDN connection reset while loading a payment-method icon was recorded as a
fatal crash on two app versions; the main thread was idle in the run loop the
whole time.

## Verification recipe
A widget test against the test harness's failing HTTP (Flutter answers 400)
asserting no exception and no error UI; a sweep banning the leaking loader API;
classifier tests for each demotion.
