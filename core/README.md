# core/ — the kit for any project

Nothing here mentions a stack. Packs (`../packs/`) add stack-specific rules,
agents, skills, eval templates and gates on top.

| Folder | Article part | What |
| --- | --- | --- |
| `AGENTS.global.md` | 2, 5 | Operating rules every agent follows in every repo |
| `templates/` | 1, 2, 3 | Brief, handoff, project page, person, rule, skill, and a blank `brain/` |
| `prompts/` | 1, 2, 5 | Copy-paste prompts: interview, update the brain, cleanup, editor… |
| `skills/` | 1–7 | write-brief, capture-skill, lesson-to-rule, handoff, taste-review, build-eval, run-eval, improve-skill-loop, contract-change, nightly-review, morning-briefing |
| `agents/` | 5, 6 | producer-manager, cross-model-reviewer, taste-editor |
| `evals/` | 4 | Method, case template, runner |
| `project-kit/` | 2, 6 | What `scripts/adopt.sh` copies into a repo |
| `routines/` | 7 | Morning briefing, nightly review (draft-only) |
