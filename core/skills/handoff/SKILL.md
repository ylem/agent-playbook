---
name: handoff
description: Write handoff.md so a fresh session can continue this work. Use when I say "handoff", "we'll continue in a new session", "write a handoff", or when you notice you are repeating yourself or forgetting earlier instructions.
---

# Handoff

Long sessions rot: old instructions, dead ends and tool output pile up and
answers get worse. Restart often; this makes restarting cheap.

Done looks like: `core/templates/handoff.md` filled in, under one page, saved
in the repo root as `handoff.md` (team work) or in the kit's
`handoffs/YYYY-MM-DD-<repo>-<slug>.md` (personal). Tell me the path and the
one line to paste into the new session: "Read <path> and continue."

## Steps
1. Decided, and why — decisions without the why get re-litigated.
2. Finished / left to do (ordered).
3. Files that matter, each with why.
4. What we tried that didn't work, and why — the most valuable section.
5. The command that shows the current state (tests, git status, build).
6. Update the brain first (`core/prompts/update-the-brain.md`) so nothing
   durable lives only in the handoff.

## Mistakes to avoid
- Pasting logs. Summarise; link files instead.
