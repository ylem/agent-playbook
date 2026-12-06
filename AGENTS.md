# AGENTS.md — working on this repo

This repo is a kit plus my live memory. Read `core/AGENTS.global.md` first; it
applies here too.

## Rules for changing the kit

1. **`core/` never mentions a stack.** No Flutter, React, Shopify or any vendor
   in `core/`. If a core file needs "if Flutter… else…", that part belongs in a pack.
2. **Packs only add.** A pack may add rules, agents, skills, eval templates and
   gates. It never redefines how briefs, the brain or evals work.
3. **Create a pack only from real, repeated content** (two or more real
   occurrences in a real project). No empty placeholder packs.
4. **No employer material in `core/` or `packs/`.** Patterns only: the rule,
   an anonymised counter-example, the verification. Real incidents, app ids,
   ticket numbers and brand names stay in their own repos.
   `scripts/check_kit.py` enforces a banned-terms list.
5. **One page per file** where possible (~60 lines). Split instead of growing.
6. Every skill has `name` (= folder name) and a `description` written in the
   words I would use to ask for the job.
7. Run `python3 scripts/check_kit.py` before every commit; it must pass.

## Rules for `brain/`

`brain/`, the contents of `briefs/` and `handoffs/` are private and gitignored:
this repo is public. Never commit them, and never copy their content into
`core/`, `packs/` or `docs/`. See `brain/README.md`. Never delete a fact: correct it and say what changed.
