#!/usr/bin/env python3
"""Add the kit (core project-kit + chosen packs) to a repo. Dry run unless --apply.

Never overwrites: a file that exists with other content gets the kit's version
beside it as <file>.kit-new, to merge by hand. Records what was adopted in
.claude/kit.json.

Usage: adopt.py <repo> [--pack NAME ...] [--orchestrator] [--apply]
"""
import argparse
import datetime as dt
import json
import os
import shutil
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
PK = KIT / "core/project-kit"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", type=Path)
    ap.add_argument("--pack", action="append", default=[])
    ap.add_argument("--orchestrator", action="store_true")
    ap.add_argument("--apply", action="store_true")
    a = ap.parse_args()
    repo = a.repo.expanduser().resolve()
    if not repo.is_dir():
        raise SystemExit(f"not a folder: {repo}")
    for p in a.pack:
        if not (KIT / "packs" / p / "README.md").exists():
            raise SystemExit(f"unknown pack '{p}'. Available: "
                             + ", ".join(d.name for d in (KIT / "packs").iterdir() if d.is_dir()))

    files = [(PK / "AGENTS.md.tmpl", "AGENTS.md"), (PK / "CLAUDE.md.tmpl", "CLAUDE.md"),
             (PK / "settings.json.tmpl", ".claude/settings.json"),
             (PK / "evals.README.md", "evals/README.md"),
             (PK / "scripts/sync_agent_rules.py", "scripts/agents/sync_agent_rules.py")]
    files += [(r, f".claude/rules/{r.name}") for r in sorted((PK / "rules").glob("*.md"))]
    if a.orchestrator:
        files.append((PK / "orchestrator.yaml.tmpl", ".ai-studio/orchestrator.yaml"))
    skills, notes = [], []
    for p in a.pack:
        pd = KIT / "packs" / p
        files += [(r, f".claude/rules/{r.name}") for r in sorted((pd / "rules").glob("*.md"))]
        files += [(g, f".claude/agents/{g.name}") for g in sorted((pd / "agents").glob("*.md"))]
        skills += [s for s in sorted((pd / "skills").glob("*")) if (s / "SKILL.md").exists()]
        for extra in sorted((pd / "project-kit").glob("*")) if (pd / "project-kit").exists() else []:
            if extra.name == "mcp.json":
                files.append((extra, ".mcp.json"))
            elif extra.suffix in {".mjs", ".py", ".sh"}:
                files.append((extra, f"scripts/{extra.name}"))
            else:
                notes.append(f"merge by hand: packs/{p}/project-kit/{extra.name}"
                             + (" → gates in CI / .ai-studio/orchestrator.yaml" if "gates" in extra.name else
                                " → .claude/settings.json hooks"))

    ops = []
    for src, dest in files:
        d = repo / dest
        if not d.exists():
            ops.append(("add", src, d))
        elif d.read_bytes() != src.read_bytes():
            new = d.with_name(d.name + ".kit-new")
            if not (new.exists() and new.read_bytes() == src.read_bytes()):
                ops.append(("kit-new", src, new))
    for s in skills:
        d = repo / ".agents/skills" / s.name
        if not d.exists():
            ops.append(("add-dir", s, d))
        link = repo / ".claude/skills" / s.name
        if not (link.exists() or link.is_symlink()):
            ops.append(("link", Path(os.path.relpath(d, link.parent)), link))

    meta = {"kit": str(KIT), "packs": sorted(set(a.pack)), "adopted": dt.date.today().isoformat()}
    ops.append(("meta", json.dumps(meta, indent=2) + "\n", repo / ".claude/kit.json"))

    for kind, src, dest in ops:
        label = {"add": "add     ", "kit-new": "KIT-NEW ", "add-dir": "add dir ", "link": "link    ",
                 "meta": "record  "}[kind]
        print(f"{'' if a.apply else '[dry run] '}{label}{dest.relative_to(repo)}")
        if not a.apply:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if kind in ("add", "kit-new"):
            shutil.copy2(src, dest)
        elif kind == "add-dir":
            shutil.copytree(src, dest)
        elif kind == "link":
            os.symlink(src, dest)
        else:
            dest.write_text(src)
    for n in notes:
        print("note:", n)
    news = [d for k, _, d in ops if k == "kit-new"]
    if news:
        print(f"\n{len(news)} file(s) already existed: merge each *.kit-new by hand, then delete it.")
    print("\nNext: python3 scripts/agents/sync_agent_rules.py   (gives other agents the rules too)")
    if not a.apply:
        print("Dry run only. Add --apply to write.")


if __name__ == "__main__":
    main()
