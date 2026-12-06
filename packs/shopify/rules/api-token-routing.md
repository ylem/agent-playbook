---
trigger: model_decision
description: "Each Shopify API gets its own endpoint and its own token; admin tokens never reach a client"
---

# Each Shopify API gets its own endpoint and token; admin tokens never reach a client

| API | For | Auth |
| --- | --- | --- |
| Admin GraphQL | app backends, embedded admin apps | app's offline/online token, server-side only |
| Storefront | public catalog, carts, checkout URL | `X-Shopify-Storefront-Access-Token` |
| Customer Account | logged-in customer data | `Authorization: Bearer <customer token>` via OAuth PKCE |

## The rule
1. Never put an Admin token (`shpat_…`) in a mobile app, browser bundle or
   app config. Admin calls happen in loaders/actions or a backend.
2. Never conflate endpoints or headers between Storefront and Customer Account.
3. New Customer Accounts: OAuth PKCE with the hosted login; never the
   Storefront `customerAccessTokenCreate` mutation.
4. Linking a signed-in customer to a cart: Storefront `cartBuyerIdentityUpdate`
   with the customer token as a **variable**, not a header; on every platform.
5. Checkout: the cart's `checkoutUrl` in Shopify's checkout sheet/web view;
   never a hand-built checkout.

## Verification recipe
```bash
grep -rn "shpat_" --include='*.*' . | grep -v node_modules   # must be empty in client code
```
Before shipping checkout changes, query `cart { buyerIdentity { customer { id } } }`
right before checkout on each platform: non-null when signed in.
