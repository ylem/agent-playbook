# brain/ — my memory for agents

Agents read this before any task (see `core/AGENTS.global.md`). Plain files, in
git, so every change has a history and any agent or model can read them.

| File | Holds |
| --- | --- |
| `me.md` | Who I am, how I decide, what I care about |
| `voice.md` | How I write, in Chinese and English, with real examples I love and hate |
| `facts.md` | True things agents may state about me and my work |
| `decisions.md` | What I decided, when, and why (append-only, dated) |
| `taste.md` | Work I love/hate, always/never, the bar. Grows from rejections |
| `inbox.md` | Quick notes during the day; sorted into the other files later |
| `annoyances.md` | Everything slow, manual or broken. Weekly: fix the costliest |
| `people/` | One page per person I work with (relationship context only) |
| `projects/` | One page per project: goal, status, links, what we tried |
| `proposed/` | Nightly review writes proposals here; I approve in the morning |

## Rules

1. Never delete. Add new facts with today's date (`YYYY-MM-DD`). When a fact is
   wrong, fix it and note what changed: `(was: …, changed 2026-12-06)`.
2. If two files disagree, ask me which is right; do not pick one.
3. If unsure whether something is true, ask instead of guessing.
4. About a page per file (~60 lines). When one runs longer, split it.
5. Project pages **point** to the repo's own `AGENTS.md`/rules/docs; they never
   copy them. The repo is the source of truth for its code.
6. No secrets, ever: no tokens, passwords, card or account numbers.
7. Lines marked `(draft — confirm)` were written by an agent from what it saw;
   they become facts only after I confirm them.

## Upkeep

- End of every task: `core/prompts/update-the-brain.md`.
- End of day: sort `inbox.md` into the right files.
- Weekly: `core/prompts/weekly-cleanup.md`.
- You know it works when you stop repeating yourself to agents.
