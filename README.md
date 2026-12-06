# agent-playbook

A plain-file setup for working with AI coding agents (Claude Code, Codex,
Antigravity, cloud bots): a way to **brief** them, a **memory** they read,
**skills** for jobs you repeat, **evals** that show whether any of it works,
and **packs** of rules for different kinds of projects.

Everyone uses the same models. The difference is the setup around the model.
This repo is that setup, written down as files you can read, version and move
to whichever model or tool is best next month.

It started from Greg Isenberg's article *"How to get dangerously good with AI
agents"* (Dec 2026) and grew from applying it to two real codebases: a
multi-brand Flutter commerce app and a Shopify embedded admin app.

## What's inside

| Folder | What it is |
| --- | --- |
| [`core/`](core/) | Works for **any** project: global agent rules, templates, prompts, 11 skills, 3 agents, an eval method and runner, the files copied into repos, scheduled routines |
| [`packs/`](packs/) | Add-ons per kind of project: [`mobile-app-dev`](packs/mobile-app-dev/), [`shopify`](packs/shopify/), [`web-app-dev`](packs/web-app-dev/) |
| [`scripts/`](scripts/) | `install.sh`, `adopt.sh`, `new-worktree.sh`, `check_kit.py` |
| `brain/` | Your memory, read by agents before every task. Created from [`core/templates/brain`](core/templates/brain/) by `install.sh`; gitignored, so it stays private |
| `briefs/`, `handoffs/` | Working folders for task briefs and session handoffs (contents gitignored) |
| [`docs/`](docs/) | [Adopting the kit](docs/adopting.md), [how the article maps to this repo](docs/article-mapping.md), [writing a pack](docs/writing-a-pack.md) |

**Core skills:** write-brief · capture-skill · lesson-to-rule · handoff ·
taste-review · build-eval · run-eval · improve-skill-loop · contract-change ·
nightly-review · morning-briefing.
**Core agents:** producer-manager (runs briefs in parallel) ·
cross-model-reviewer (a different vendor reviews the work) · taste-editor.

## How it works: two layers

1. **Once per machine** (`install.sh`): links the global rules, core skills
   and core agents into `~/.claude`. Every session in every repo then reads
   your brain, follows the "ask me first" rules and can use the core skills.
   Personal: nothing changes in any repo.
2. **Once per repo** (`adopt.sh`): copies an `AGENTS.md`, default rules, the
   chosen packs' rules/skills/agents, a rule-sync script and an `evals/`
   folder into the repo, so the team shares them in git.

A project uses `core` plus any number of packs:

| Project | Packs |
| --- | --- |
| Flutter / mobile app | `mobile-app-dev` (+ `shopify` if it talks to Shopify) |
| Shopify admin app or backend | `web-app-dev` + `shopify` |
| JS/TS web app | `web-app-dev` |
| Anything else | core only (a pack comes once its lessons repeat) |

## Quick start

Requirements: git, Python 3.10+, Node 18+ (for the Shopify check), and
Claude Code. Other tools work through `AGENTS.md`.

```bash
git clone https://github.com/ylem/agent-playbook.git ~/Projects/agent-playbook
cd ~/Projects/agent-playbook

# 1. Link it into ~/.claude and create your private brain/ (dry run first; never overwrites)
scripts/install.sh
scripts/install.sh --apply

# 2. Fill in the brain: paste core/prompts/interview.md into your agent
#    (25 questions, one at a time). brain/ is gitignored; to version it,
#    make it its own private repo (e.g. agent-playbook-brain): cd brain && git init

# 3. Add it to a project (dry run first; existing files get a *.kit-new beside them)
scripts/adopt.sh ~/code/my-app --pack web-app-dev --pack shopify
scripts/adopt.sh ~/code/my-app --pack web-app-dev --pack shopify --apply
cd ~/code/my-app && python3 scripts/agents/sync_agent_rules.py
```

Then fill in the project's `AGENTS.md` (overview, exact commands,
architecture rules); it is the file every agent reads. Full walkthrough,
including repos that already have an AI setup: [`docs/adopting.md`](docs/adopting.md).

## The daily loop

1. **Brief** every non-trivial task: Goal, Context, Done looks like, Avoid,
   Check your work, then "ask me up to five questions" ([template](core/templates/brief.md)).
2. Agents **read the brain** first and **update it** at the end of each task.
3. A job done twice becomes a **skill** (`capture-skill`).
4. A repeatable bug becomes a **rule** with a verification recipe (`lesson-to-rule`).
5. A skill that matters gets an **eval**: about 20 real cases, a third of them hard,
   5 held back, a pass/fail grader run on a different vendor's model, 3 runs
   per case ([method](core/evals/README.md)). Then let an agent improve the
   skill file overnight, keeping only changes that raise the pass rate.
6. Several independent briefs at once: one worktree each, a manager agent,
   a reviewer from another lab, one summary back.
7. A **nightly review** proposes brain and skill changes into
   `brain/proposed/`; you approve them in the morning.

## Safe by default

- Scripts dry-run unless you pass `--apply`, and never overwrite your files.
- Agents ask before anything that sends, pays, deletes, deploys, submits or
  pushes ([global rules](core/AGENTS.global.md)).
- Routines are draft-only until their drafts have been approved ten times in a row.
- Eval cases that contain company code or data stay in that project's repo.
- `scripts/check_kit.py` (also the pre-commit hook: `git config core.hooksPath .githooks`)
  keeps brand names, ticket ids and stack terms out of the reusable parts.

## Writing your own pack

Only from lessons that have really repeated: generalise the rule, anonymise
the incident, keep the verification. See [`docs/writing-a-pack.md`](docs/writing-a-pack.md).

## Status

Phase 1. Every script has been run, including its failure cases. The eval
runner was tested with stand-in worker and judge commands; real models are
configured per eval in `eval.json`. The morning briefing waits for email and
calendar connectors. Re-running `adopt.sh` can't yet tell a file you edited
from an older kit version.

## License

MIT, see [LICENSE](LICENSE).

## Credits

Built on Greg Isenberg, *"How to get dangerously good with AI agents"*
(December 2026). What the article covers and where each part lives here:
[`docs/article-mapping.md`](docs/article-mapping.md).
