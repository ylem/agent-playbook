# mobile-app-dev pack

For iOS/Android apps, Flutter-first. Most rules also hold for native and
React Native apps; Flutter-only parts are marked.

| Adds | Files |
| --- | --- |
| Rules | variant-isolation, per-variant-config, signing-identity, async-state-safety, network-assets-degrade, deep-links-per-variant, store-review-preflight |
| Agents | app-store-reviewer (read-only, fetches guidelines live), release-engineer, mobile-qa |
| Skills | crash-autofix, store-release |
| Evals | `evals/crash-fix/` — crash → fix case template and grader |
| Gates | `project-kit/gates.yaml` (Flutter), `project-kit/hooks.json` |

"Variant" = flavor / brand / white-label target: one codebase, several apps.
