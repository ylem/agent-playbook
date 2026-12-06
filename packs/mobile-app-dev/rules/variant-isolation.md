---
trigger: model_decision
description: "A change for one app variant must not change another; variant values come from tokens and registries, never from variant checks in UI"
---

# A change for one variant must not change another

Shared widgets are shared code: editing a literal for one brand changes every
brand. And a variant check written before a new variant existed silently gives
the new one the `else` branch.

## The rule
1. UI reads one semantic token (`colors.background`, `theme.buttonRadius`);
   each variant supplies its value in the theme layer. No `if (variant == X)`
   in widgets/pages.
2. Variant → value mappings are exhaustive switches with no default, so a new
   variant is a compile error until someone decides.
3. A variant-scoped request that can't be isolated yet: stop, name the other
   variants that would change, propose a new token.
4. One decision = one token. Two booleans for one layout will drift.
5. Shared assets per variant: a shared widget never names a variant-only asset
   path; use a nullable getter with a generic fallback.

```text
❌ if (variant == brandA) color = gray1000;
✅ color = AppColors.background;   // resolved per variant in the theme layer
```

## Counter-example — the cost
A screen asked for on one brand was switched to a "simple" style in a shared
view; a second brand's page changed too. Elsewhere a layout check written for
one brand gave a new brand the other branch, and nobody chose it.

## Verification recipe
Per-variant widget/golden tests with exact values; after a variant-scoped
change only that variant's goldens may change. A sweep test that fails on new
variant checks in presentation code (shrink-only baseline).
