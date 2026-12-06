# Evals for Shopify work

## Contract fixtures (shared by producer and consumer)
```
<producer-repo>/evals/contract-fixtures/<date>-<component>.json   captured Storefront → business JSON
<consumer-repo>/test/fixtures/contract/<same name>.json            same file, copied (or a submodule)
```
- Producer test: serialising the stored entry gives exactly the fixture.
- Consumer test: parsing the fixture gives the expected model; unknown fields
  ignored; optional fields missing → still parses.

## Agent eval ideas (cases stay in the repo)
- `add-metaobject-field`: past field additions as cases (input = the request,
  great = the merged change). Checks: every TOML changed; registry, editor,
  contract doc and fixture updated; deploy list present; no deploy run.
- Mechanical check (`check.sh`): `node scripts/check-toml-sync.mjs` and the
  repo's registry check pass on the agent's patch.
