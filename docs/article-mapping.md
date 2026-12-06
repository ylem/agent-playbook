# The article → this kit

Greg Isenberg, "How to get dangerously good with AI agents" (Dec 2026).

| Part | Idea | Where it lives here |
| --- | --- | --- |
| 0. Where agents live | Local folder agents vs cloud bots; keep memory/skills/evals as plain files either way | This repo is the plain-file copy. Cloud bots: paste `core/AGENTS.global.md` into the bot description; point it at `brain/` |
| 1. Brief like a new hire | Goal / Context / Done / Avoid / Check / 5 questions; plan first; disagree; fix the brief, not the output; save briefs | `core/templates/brief.md`, `core/skills/write-brief`, `core/prompts/disagree-with-me.md`, `briefs/` |
| 2. Memory | brain folder read before every task; date facts; one page per file; weekly cleanup; inbox; handoff for context rot; subagents for reading | `brain/`, `core/AGENTS.global.md`, `core/prompts/{interview,update-the-brain,weekly-cleanup,sort-inbox}.md`, `core/skills/handoff` |
| 3. Skills | Do once, correct, capture; description = phrases I say; mistakes log; reasons in steps; test in a fresh session | `core/skills/capture-skill`, `core/templates/skill.md`; repo skills in `<repo>/.agents/skills` |
| 4. Evals | Read 30 sessions; 20 cases, a third hard; pass/fail grader on another model; calibrate; 3 runs; cost; 5 held out; ablate; improve loop | `core/evals/`, `core/skills/{build-eval,run-eval,improve-skill-loop}` |
| 5. Taste & agency | taste.md from rejections; find-my-rules; editor agent; annoyances list; refuse the first no; decide-alone list | `brain/taste.md`, `brain/annoyances.md`, `core/agents/taste-editor.md`, `core/prompts/{find-my-rules,three-other-ways}.md`, autonomy in `core/AGENTS.global.md` |
| 6. Several agents | Separate worktrees; manager agent; reviewer on a different lab's model; batch reviews; backlog; strong model plans, cheap model builds | `core/agents/{producer-manager,cross-model-reviewer}.md`, `scripts/new-worktree.sh`, `core/project-kit/orchestrator.yaml.tmpl`, `briefs/backlog/` |
| 7. Tools & schedule | Connect read-only first; skill → schedule; morning brief; nightly review ("dreaming"); draft-only until 10 approvals; secrets in vaults | `core/routines/`, `core/skills/{morning-briefing,nightly-review}`, `brain/proposed/` |
| Shortcut | Have the agent set it up with you | This repo + `scripts/adopt.sh` |

## Added beyond the article
- **Packs** (`packs/`): stack-specific rules, agents, skills, gates on top of core.
- **Lesson → rule** (`core/skills/lesson-to-rule`): repeatable bugs become rule
  files with a verification recipe (from a production app's practice).
- **Contract change** (`core/skills/contract-change`): two repos sharing a payload.
- **Kit lint** (`scripts/check_kit.py`): keeps employer details out of the kit.
