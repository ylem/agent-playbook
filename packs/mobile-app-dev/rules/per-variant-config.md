---
trigger: model_decision
description: "Each build ships only its own variant's config, in one copy, with only public-by-design values"
---

# Each build ships only its own variant's config — one copy, public values only

Anything bundled into an app can be read by anyone who unzips it. Bundling
every variant's config into every build hands one brand's wiring to another
brand's users; a second copy of a config (native asset folder, Xcode resource)
skips whatever protects the first.

## The rule
1. Config assets are gated per variant at build time (e.g. Flutter pubspec
   `flavors:`), so a build carries only its own.
2. A config exists in exactly one place. Build scripts read it in place; they
   never copy it into native asset folders or app resources.
3. Only public-by-design values. Server secrets (admin tokens, signing keys,
   private API keys) never go in app config, encrypted or not: an embedded key
   only raises the cost of reading it.
4. A missing config section degrades (falls back to something usable); it
   never throws during app start or a state-holder's constructor.
5. Verify the artifact (unzip the APK/IPA), not the build script's intent.

## Counter-example — the cost
A release shipped a config missing one section; a screen's state-holder read
it in its constructor and threw, and the framework cached the failure: the tab
crashed on every tap for the life of the install.

## Verification recipe
```bash
unzip -l app-release.apk | grep -i config      # only this variant's file(s)
```
Plus a test that loads each config with a section removed and expects a fallback.
