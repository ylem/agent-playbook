---
trigger: model_decision
description: "Tokens, API calls and secrets stay on the server; server-only code is marked so it can never enter the client bundle"
---

# Server code and secrets never reach the client bundle

## The rule
1. Every call that needs a token runs server-side (loaders/actions, route
   handlers, API routes). The browser never sees an access token.
2. Mark server-only modules so the bundler refuses them in client code
   (`*.server.js` in React Router/Remix, `server-only` in Next).
3. Never trust ids from the client: check format, type and that the resource
   belongs to the current tenant/shop before a mutation.
4. Missing references (deleted product/record) are shown as missing, never
   silently dropped.

## Verification recipe
```bash
npm run build && grep -rlE "shpat_|sk_live_|BEGIN PRIVATE KEY" build/client 2>/dev/null   # must be empty
```
