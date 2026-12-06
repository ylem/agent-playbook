#!/usr/bin/env python3
"""Lint the kit before committing. Exit 1 on errors; warnings are printed only.

Checks: skill/agent/rule frontmatter, rules have a verification recipe,
banned employer terms outside brain/, briefs/ and handoffs/, no stack terms in core/,
relative markdown links resolve, files stay about a page long.
"""
import re
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)
STACK = re.compile(r"\b(flutter|dart|swift|kotlin|react|shopify|prisma|npm|xcode|gradle|firebase|crashlytics)\b", re.I)
EXEMPT_BANNED = ("brain/", "briefs/", "handoffs/", ".git/")
errors, warnings = [], []


def rel(p):
    return str(p.relative_to(KIT))


def fields(p):
    m = FM.match(p.read_text())
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def check_frontmatter():
    for p in list(KIT.glob("core/skills/*/SKILL.md")) + list(KIT.glob("packs/*/skills/*/SKILL.md")):
        f = fields(p)
        if f is None:
            errors.append(f"{rel(p)}: no frontmatter")
            continue
        if f.get("name") != p.parent.name:
            errors.append(f"{rel(p)}: name '{f.get('name')}' != folder '{p.parent.name}'")
        d = f.get("description", "")
        if not d:
            errors.append(f"{rel(p)}: no description")
        elif len(d) > 1024:
            errors.append(f"{rel(p)}: description over 1024 chars")
        elif "use when" not in d.lower():
            warnings.append(f"{rel(p)}: description has no 'Use when …' trigger phrases")
    for p in list(KIT.glob("core/agents/*.md")) + list(KIT.glob("packs/*/agents/*.md")):
        f = fields(p) or {}
        for k in ("name", "description"):
            if not f.get(k):
                errors.append(f"{rel(p)}: agent missing '{k}'")
        if f.get("name") and f["name"] != p.stem:
            errors.append(f"{rel(p)}: agent name '{f['name']}' != file name")
    for p in list(KIT.glob("core/project-kit/rules/*.md")) + list(KIT.glob("packs/*/rules/*.md")):
        f = fields(p) or {}
        for k in ("trigger", "description"):
            if not f.get(k):
                errors.append(f"{rel(p)}: rule missing '{k}'")
        if "## Verification recipe" not in p.read_text():
            errors.append(f"{rel(p)}: rule has no '## Verification recipe'")


def check_terms():
    src = KIT / "brain/banned_terms.txt"
    if not src.exists():
        warnings.append("no brain/banned_terms.txt: employer/brand names are not checked "
                        "(copy scripts/banned_terms.example.txt)")
        return check_stack_terms()
    pats = [re.compile(l.strip(), re.I) for l in src.read_text().splitlines()
            if l.strip() and not l.startswith("#")]
    for p in KIT.rglob("*"):
        r = rel(p) if p.is_file() else ""
        if not r or r.startswith(EXEMPT_BANNED):
            continue
        if p.suffix not in {".md", ".py", ".sh", ".mjs", ".json", ".yaml", ".tmpl", ".txt"}:
            continue
        text = p.read_text(errors="ignore")
        for pat in pats:
            for m in pat.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                errors.append(f"{r}:{line}: banned term '{m.group(0)}' (employer/brand/ticket detail)")
    check_stack_terms()


def check_stack_terms():
    for p in KIT.glob("core/**/*.md"):
        if "templates/brain" in str(p):
            continue
        text = p.read_text()
        for m in STACK.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            errors.append(f"{rel(p)}:{line}: stack term '{m.group(0)}' in core/ (belongs in a pack)")


def check_links_and_size():
    link = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
    for p in KIT.rglob("*.md"):
        r = rel(p)
        if r.startswith(".git/"):
            continue
        text = p.read_text()
        for m in link.finditer(text):
            target = m.group(1)
            if re.match(r"^[a-z]+:", target):
                continue
            if not (p.parent / target).exists():
                errors.append(f"{r}: broken link '{target}'")
        n = text.count("\n")
        limit = 80 if r.startswith("brain/") else 130
        if n > limit:
            warnings.append(f"{r}: {n} lines (over ~{limit}); consider splitting")


def main():
    check_frontmatter()
    check_terms()
    check_links_and_size()
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:  ", e)
    skills = len(list(KIT.glob("core/skills/*/SKILL.md"))) + len(list(KIT.glob("packs/*/skills/*/SKILL.md")))
    rules = len(list(KIT.glob("core/project-kit/rules/*.md"))) + len(list(KIT.glob("packs/*/rules/*.md")))
    print(f"\n{skills} skills, {rules} rules, {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
