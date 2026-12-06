---
name: capture-skill
description: Turn the job we just did (with my corrections) into a reusable one-page skill. Use when I say "turn this into a skill", "save this as a skill", "make a skill for this", or after a job I have done twice.
---

# Capture a skill

Done looks like: `<repo>/.agents/skills/<name>/SKILL.md` for a repo-specific
job (linked into `.claude/skills/`), or `core/skills/<name>/` /
`packs/<pack>/skills/<name>/` in the kit if it is general. One page.

## Steps
1. Re-read this session: the steps that worked, the order, and **every
   correction I made**.
2. Name it after the job in my words (kebab-case). The `description` decides
   whether an agent ever uses it, so write it with the phrases I say out loud.
3. Write with `core/templates/skill.md`: when to use, steps in order with the
   reason for each ("never estimate a number, because people forward this"),
   checks before finishing, and a dated **Mistakes to avoid** line per
   correction.
4. One job per skill. If it does two things, make two skills.
5. Add useful extras as files in the folder: 1–3 examples of output I loved, a
   template, a short script.
6. Test it: open a fresh session with no history and ask for the job. If you
   need to add context in chat, that context belongs in the file.

## Before you finish
- [ ] `name` equals the folder name; description ≤ 1024 chars.
- [ ] Says what finished looks like, so the agent knows when to stop.
- [ ] No employer-specific content if it goes in the kit (`scripts/check_kit.py`).
