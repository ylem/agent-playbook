# routines/ — work that starts on its own

Pattern: do a job by hand once → save it as a skill → put the skill on a
schedule. Every routine starts **draft-only**; after its drafts have been
right ten times in a row, it may run without me (record that in
`brain/decisions.md`).

| Routine | When | Skill | Status |
| --- | --- | --- | --- |
| `nightly-review.md` | 23:00 daily | `core/skills/nightly-review` | ready |
| `morning-briefing.md` | 07:30 weekdays | `core/skills/morning-briefing` | waiting for email/calendar choice |

## How to schedule
- **Claude scheduled task** (runs in the cloud or on this computer): ask
  Claude "create a scheduled task" with the prompt from the routine file. A
  run that needs local files must be set to require this computer.
- **Local cron + Claude Code CLI** (laptop must be awake):
  `0 23 * * * cd ~/Projects/better_ai_work_style && claude -p "$(cat core/routines/nightly-review.md | sed -n '/^```prompt/,/^```/p' | sed '1d;$d')" >> ~/.ai-routines.log 2>&1`

Connect tools one at a time, read-only first, with a small test task after each.
Passwords and keys stay in the tool's vault, never in a prompt.
