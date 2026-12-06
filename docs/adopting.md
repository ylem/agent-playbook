# Adopting the kit in a project

Two levels: once per machine, then once per repo.

## 1. Once per machine
```bash
scripts/install.sh            # dry run
scripts/install.sh --apply
```
Creates `brain/` from `core/templates/brain` if missing, writes
`~/.claude/kit.md` (kit + brain paths, imports `core/AGENTS.global.md`), adds
one import line to `~/.claude/CLAUDE.md`, and links the core skills and agents
into `~/.claude/skills` and `~/.claude/agents`. Personal: no repo changes.

## 2. Once per repo
```bash
scripts/adopt.sh <repo> --pack <name> [--pack <name>]           # dry run
scripts/adopt.sh <repo> --pack <name> [--pack <name>] --apply
cd <repo> && python3 scripts/agents/sync_agent_rules.py
```
1. Read the dry run. `KIT-NEW` = the file exists; the kit's version is written
   beside it as `*.kit-new`. Merge by hand, then delete the `.kit-new` file.
2. Fill in `AGENTS.md`: overview, exact commands, architecture rules.
3. Add the pack's `project-kit/gates.yaml` (and `hooks.json`) to CI and settings.
4. Add `brain/projects/<repo>.md` (template: `core/templates/project-page.md`);
   list linked projects if it shares a contract with another repo.
5. Commit in the repo. Then grow it while working: a job done twice → a skill;
   a repeatable bug → a rule; a skill that matters → an eval in `<repo>/evals/`.

## Three kinds of repo
- **New or nearly empty:** apply in full; fill in `AGENTS.md`.
- **Existing, little AI setup:** apply, merge the `.kit-new` files, move any
  big `CLAUDE.md` content into `AGENTS.md` (every tool reads it) at about a
  page per file.
- **Mature setup already:** don't apply wholesale; use the dry run as a
  checklist and add only what's missing (usually evals, brief fields,
  contract fixtures).
- **Can't commit AI files** (policy): apply, then list the added paths in
  `.git/info/exclude`.

## Other tools
- Codex reads the repo's `AGENTS.md`; for the global rules, put
  `core/AGENTS.global.md` and your brain path in `~/.codex/AGENTS.md`.
- Antigravity-style tools get rules through the sync script.
- Cloud bots: paste `core/AGENTS.global.md` into the bot's description.

## When the kit changes
Core skills and agents are symlinks: they update everywhere. Repo copies do
not: re-run `adopt.sh`, and changed kit files appear as `*.kit-new` to merge.
`.claude/kit.json` records each repo's packs. A rule a repo learns that would
help elsewhere goes back into a pack, generalised (`docs/writing-a-pack.md`).
