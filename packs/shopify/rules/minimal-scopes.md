---
trigger: model_decision
description: "Request the smallest set of Shopify scopes; every scope has a written reason; adding one plans the re-consent"
---

# Smallest scopes, each with a reason

1. Each scope in the TOML has a one-line reason in the repo docs (`write_files`
   — staged uploads for images/video; `write_translations` + `read_locales` —
   market overrides).
2. `write_*` implies `read_*`; don't request both.
3. Adding a scope forces merchants through re-authorisation on next open:
   say so in the change and the release notes.
4. Remove scopes nothing uses.

## Verification recipe
Every scope in `access_scopes` appears in the scopes table in the docs, and a
search finds the code that needs it.
