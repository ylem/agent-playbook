# shopify pack

For any project that talks to Shopify: mobile/web storefront clients
(Storefront + Customer Account APIs) and embedded admin apps (Admin API,
app TOML config, metaobjects).

| Adds | Files |
| --- | --- |
| Rules | api-token-routing, api-version-pinning, graphql-from-docs, metaobject-facts, app-environment-isolation, minimal-scopes, consumers-read-a-contract |
| Skills | add-metaobject-field, shopify-app-release, storefront-contract-check |
| Evals | `evals/README.md` — contract fixtures shared by producer and consumer repos |
| Kit | `project-kit/check-toml-sync.mjs` (all app TOMLs' metaobject definitions match), `project-kit/mcp.json` (Shopify dev MCP) |

Facts marked "(verified YYYY-MM)" came from a real POC; Shopify changes
quarterly, so re-check the docs when a version moves.
