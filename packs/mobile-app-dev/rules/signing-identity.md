---
trigger: model_decision
description: "Signing identities map explicitly per variant, and every bundle's provisioning profile is refreshed together"
---

# Signing: explicit per variant, every bundle's profile refreshed together

An iOS build embeds one provisioning profile per bundle (app + each extension)
and validates all of them at install. Refreshing one leaves devices that can't
install, with an error ("integrity could not be verified") that names neither.

## The rule
1. Variant → signing identity / export options / keystore / project id is an
   explicit case per variant with a failing default. Secret names per variant
   have no fallback to another variant's secret.
2. Refresh the app and extension profiles together, derived from the export
   options file, never from a hand list. Verify the pair agrees before
   updating any secret.
3. CI verifies the built artifact: every embedded profile provisions the same
   devices; the artifact is signed with this variant's identity.
4. Release identifiers (bundle id, package name, store app id) are read from
   the build config, never retyped.

## Counter-example — the cost
Two of three brands had app and extension ad-hoc profiles with different
device lists for ~10 weeks; only newly added testers failed to install, one
"works on my phone" report at a time.

## Verification recipe
A script that unpacks the IPA, decodes each `embedded.mobileprovision` and
diffs the device lists; run it in the release lane between build and distribution.
