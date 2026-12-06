# Writing a pack

1. **Wait for repetition.** A pack starts when a kind of project has produced
   the same lesson or job twice in real work. Signals: `lesson-to-rule` keeps
   writing similar rules in different repos; the same skill is copied between
   repos; the nightly review proposes the same thing for two projects.
2. **Name it after the kind of work** (`mobile-app-dev`, `shopify`), not a
   repo or a company.
3. **Generalise, don't copy.** Take the rule from the repo, keep the
   invariant, the ✅/❌ shape and the verification idea; replace the incident
   with an anonymised one-paragraph counter-example. No brand names, app ids,
   ticket numbers or people (`scripts/banned_terms.txt`).
4. **Only add.** Rules, agents, skills, eval templates, gates. If you need to
   change how core works, change core (for everyone) instead.
5. **Layout:** see `packs/README.md`. Every rule has `trigger`, `description`
   and `## Verification recipe`; every skill's `name` equals its folder.
6. **Prove it:** `python3 scripts/check_kit.py` passes; `scripts/adopt.sh
   <a scratch copy of a real repo> --pack <new>` runs clean.
7. **Record** the decision in `brain/decisions.md` and list the pack in
   `packs/README.md` with the real projects behind it.

Candidates to watch (not created yet): an accounting/HMRC pack (Money8), a
game-dev pack (Godot/Roblox; Roblox already has its own plugin), a teaching pack.
