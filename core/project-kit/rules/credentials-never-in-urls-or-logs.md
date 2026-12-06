---
trigger: model_decision
description: "A credential never goes in a URL we format, an exception message or a log line"
---

# A credential never goes in a URL we format, an exception message or a log line

Some providers authenticate with a query parameter. That is their choice; what
we control is whether the secret spreads into strings we build, throw and log.
Two habits leak it and neither raises an error: formatting the URL by hand,
and re-wrapping a transport error with its own text (an HTTP client error
usually renders the full request URL, query included).

## The rule
1. Pass credentials as structured parameters or headers, never concatenated.
2. Never put a foreign exception's text into ours. Build the message from
   what you chose: operation name, status code, error type.
3. Treat observability/session-replay SDK payloads as logs: ids that embed
   access keys are stripped before sending.

```text
❌ url = base + "?key=" + apiKey;  catch (e) { throw MyError(e.toString()) }
✅ get(base, query: {key: apiKey}); catch (e) { throw MyError("lookup failed: " + e.type) }
```

## Counter-example — the cost
An address-lookup integration built its URLs with the key inline and rethrew
transport errors verbatim; callers logged the message, so every failed lookup
on a release build wrote the live key to the device log. A pentest flagged the
key in config but not this easier path to it.

## Verification recipe
```bash
grep -rnE "\?[A-Za-z_]+=\\\$\{?(api_?key|key|token|secret)" --include='*.*' src lib app 2>/dev/null
grep -rn "Exception(e.toString())\|Error(String(e))" src lib app 2>/dev/null
```
Plus a test per integration that throws a transport error containing the key
and asserts our message does not.
