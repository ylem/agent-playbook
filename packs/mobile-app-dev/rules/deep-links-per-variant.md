---
trigger: model_decision
description: "Each app variant claims only its own URL schemes and domains, explicit hosts only, with identical claims on Android and iOS"
---

# Each variant claims only its own links, identically on both platforms

A link claim in a shared manifest is claimed by every variant: the OS then
offers "Open with <other brand>" or lets the wrong app take the link.

## The rule
1. Schemes and domains are declared per variant (Android flavor overlay
   manifest; iOS per-variant build setting / entitlements), never in shared files.
2. No wildcard hosts. Explicit apex + www (+ any host the brand really serves).
3. Android filters, iOS entitlements (hosts) and the served
   apple-app-site-association (paths) agree. Parity is necessary, not
   sufficient: also list the hosts the brand actually serves.
4. Before narrowing a claim, check whether the app routes that path; if it
   does, widen the side that is missing it instead.
5. Library manifest placeholders (auth callbacks) are set per variant, not in
   defaultConfig.

## Counter-example — the cost
One shared Android intent-filter held all brands' schemes; tapping one brand's
push offered another brand's app. Later audits found paths routed on one
platform only, and a live host missing from every claim file.

## Verification recipe
Merge the manifest per variant and grep: only that variant's schemes, no
`host="*.`; a headless URL matrix test per variant (URL → app or browser →
in-app destination); on device, `adb shell am start -d <url>` opens with no chooser.
