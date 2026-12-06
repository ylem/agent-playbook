# project-kit/ — what `scripts/adopt.sh` puts in a repo

| File | Lands at | Notes |
| --- | --- | --- |
| `AGENTS.md.tmpl` | `AGENTS.md` | Shared by every agent tool. Only if absent |
| `CLAUDE.md.tmpl` | `CLAUDE.md` | Thin pointer to AGENTS.md. Only if absent |
| `rules/*.md` | `.claude/rules/` | Default rules for any stack; packs add more |
| `scripts/sync_agent_rules.py` | `scripts/agents/` | One copy of rules/skills for Claude + other agents |
| `settings.json.tmpl` | `.claude/settings.json` | Only if absent; packs add hooks |
| `orchestrator.yaml.tmpl` | `.ai-studio/orchestrator.yaml` | Only with `--orchestrator`; gates come from packs |
| `evals.README.md` | `evals/README.md` | Where this repo's eval cases live |

Existing files are never overwritten: the new version is written beside it as
`<file>.kit-new` for you to merge.
