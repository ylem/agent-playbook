---
trigger: model_decision
description: "Secrets live in the environment or a secret manager, never in the repo, logs, or client config; every env var is documented"
---

# Secrets in the environment, never in the repo

## The rule
1. `.env*` is gitignored; `.env.example` lists every variable with a dummy
   value and one line on what it is for.
2. Production secrets live in the platform's secret manager; infra code
   references them, never contains them.
3. Bare values where a tool expects them (e.g. a shop domain without
   `https://`); validate env at startup and fail with the variable's name.
4. Credentials never in URLs we format, error messages or logs
   (core rule `credentials-never-in-urls-or-logs.md`).

## Verification recipe
```bash
git ls-files | grep -E '(^|/)\.env' | grep -v '\.example$'   # must be empty
```
