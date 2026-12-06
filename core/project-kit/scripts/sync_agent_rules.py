#!/usr/bin/env python3
"""Keep one copy of rules and skills that every agent tool reads.

- Rules live once in .claude/rules/*.md. Each gets `trigger` (default
  model_decision) and `description` (default: its H1) in its frontmatter, the
  fields Antigravity-style readers need beside Claude's `paths`.
- .agents/rules.json points other agents at .claude/rules. A rule listed in
  scripts/agents/claude_only_rules.txt (`<file> — <reason>`) is excluded; a
  rule over MAX_BYTES is excluded and split at its `## ` headings into
  .agents/rules/<name>.md, <name>.part-N.md.
- Skills live once in .agents/skills/<name>/; .claude/skills/<name> is a
  symlink. A real folder created under .claude/skills is moved and linked.

Usage: sync_agent_rules.py [--check] [--root DIR]   (--check: exit 1 if out of sync)
"""
import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

MAX_BYTES = 24000
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def frontmatter(text):
    m = FM.match(text)
    return (m.group(1), text[m.end():]) if m else ("", text)


def ensure_fields(text):
    fm, body = frontmatter(text)
    keys = {line.split(":", 1)[0].strip() for line in fm.splitlines() if ":" in line}
    add = []
    if "trigger" not in keys:
        add.append("trigger: model_decision")
    if "description" not in keys:
        h1 = next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), "")
        add.append("description: " + json.dumps(h1 or "Project rule"))
    if not add:
        return text
    lines = [l for l in [fm] if l] + add
    return "---\n" + "\n".join(lines) + "\n---\n" + body


def split_rule(text):
    fm, body = frontmatter(text)
    parts, cur = [], []
    for line in body.splitlines(keepends=True):
        if line.startswith("## ") and cur and len("".join(cur).encode()) > MAX_BYTES // 2:
            parts.append("".join(cur))
            cur = []
        cur.append(line)
    parts.append("".join(cur))
    head = "---\n" + fm + "\n---\n" if fm else ""
    return [head + p for p in parts]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--root", type=Path, default=Path.cwd())
    a = ap.parse_args()
    root = a.root.resolve()
    rules_dir, agents = root / ".claude/rules", root / ".agents"
    problems, writes = [], {}

    claude_only = {}
    lst = root / "scripts/agents/claude_only_rules.txt"
    if lst.exists():
        for line in lst.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                parts = re.split(r"\s+[—-]\s+", line, maxsplit=1)
                name, reason = parts[0].strip(), (parts[1].strip() if len(parts) > 1 else "")
                if not reason:
                    problems.append(f"claude_only_rules.txt: '{name}' has no reason")
                claude_only[name] = reason

    excluded, split_out = sorted(claude_only), {}
    if rules_dir.exists():
        for rule in sorted(rules_dir.glob("*.md")):
            text = rule.read_text()
            fixed = ensure_fields(text)
            if fixed != text:
                writes[rule] = fixed
            if len(fixed.encode()) > MAX_BYTES and rule.name not in claude_only:
                excluded.append(rule.name)
                for i, part in enumerate(split_rule(fixed)):
                    name = rule.stem + (f".part-{i + 1}" if i else "") + ".md"
                    split_out[agents / "rules" / name] = part
        for name in claude_only:
            if not (rules_dir / name).exists():
                problems.append(f"claude_only_rules.txt names a missing rule: {name}")
        manifest = json.dumps({"entries": [{"path": "../.claude/rules", "exclude": sorted(set(excluded))}]},
                              indent=2) + "\n"
        writes[agents / "rules.json"] = manifest
        writes.update(split_out)

    moves, links = [], []
    cs, as_ = root / ".claude/skills", agents / "skills"
    if cs.exists():
        for d in sorted(cs.iterdir()):
            if d.is_dir() and not d.is_symlink():
                moves.append(d)
    if as_.exists():
        for d in sorted(as_.iterdir()):
            if d.is_dir() and not (cs / d.name).is_symlink():
                links.append(d)

    stale = {p: t for p, t in writes.items() if not p.exists() or p.read_text() != t}
    if a.check:
        for p in stale:
            problems.append(f"out of sync: {p.relative_to(root)}")
        problems += [f"skill not under .agents/skills: {d.relative_to(root)}" for d in moves]
        problems += [f"missing .claude/skills link: {d.name}" for d in links if d not in moves]
        print("\n".join(problems) or "agent rules and skills in sync")
        sys.exit(1 if problems else 0)

    for p, t in stale.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(t)
        print(f"wrote {p.relative_to(root)}")
    for d in moves:
        as_.mkdir(parents=True, exist_ok=True)
        target = as_ / d.name
        if target.exists():
            problems.append(f"both .claude/skills/{d.name} and .agents/skills/{d.name} exist; merge by hand")
            continue
        shutil.move(str(d), str(target))
        links.append(target)
        print(f"moved .claude/skills/{d.name} → .agents/skills/{d.name}")
    for d in links:
        link = cs / d.name
        if link.is_symlink() or link.exists():
            continue
        cs.mkdir(parents=True, exist_ok=True)
        os.symlink(os.path.relpath(d, cs), link)
        print(f"linked .claude/skills/{d.name}")
    if problems:
        print("\n".join(problems))
        sys.exit(1)


if __name__ == "__main__":
    main()
