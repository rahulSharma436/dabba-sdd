#!/usr/bin/env python3
"""Check the context tree of the monorepo.
- Each app (apps/*) and the backend (backend/) has a root CLAUDE.md with the app sections and a link to the root map.
- Each module (backend/modules/*, packages/*) has a CLAUDE.md with the module sections.
- The root CLAUDE.md lists every app, the backend and every module.
- Paths named in an app's 'Monorepo map' that do not exist are reported as warnings.
Usage: check_context_map.py [project_root]. Exit 1 on problems."""
import os, re, sys

root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
APP = ["## Purpose and users", "## Monorepo map", "## Boundaries", "## Commands", "## Where to look"]
MOD = ["## Public interface", "## Depends on", "## Invariants", "## Debugging notes"]

def subdirs(rel):
    d = os.path.join(root, rel)
    if not os.path.isdir(d):
        return []
    return [os.path.join(rel, n) for n in sorted(os.listdir(d))
            if os.path.isdir(os.path.join(d, n)) and not n.startswith(".")]

apps = subdirs("apps")
if os.path.isdir(os.path.join(root, "backend")):
    apps.append("backend")
mods = subdirs("backend/modules") + subdirs("packages")

problems, warnings = [], []
root_md = os.path.join(root, "CLAUDE.md")
root_text = open(root_md, encoding="utf-8").read() if os.path.exists(root_md) else None
if root_text is None:
    problems.append("root CLAUDE.md is missing")

def read(rel):
    p = os.path.join(root, rel, "CLAUDE.md")
    return open(p, encoding="utf-8").read() if os.path.exists(p) else None

for a in apps:
    text = read(a)
    if text is None:
        problems.append("%s: CLAUDE.md is missing" % a)
        continue
    for h in APP:
        if h not in text:
            problems.append("%s: CLAUDE.md lacks section '%s'" % (a, h))
    up = "../" * (a.count("/") + 1) + "CLAUDE.md"
    if up not in text:
        problems.append("%s: CLAUDE.md does not link to the root map (%s)" % (a, up))
    m = re.search(r"## Monorepo map(.*?)(?=\n## |\Z)", text, re.S)
    if m:
        for path in sorted(set(re.findall(r"`((?:apps|backend|packages|specs|designs|docs|tests)/[^`\s]+)`", m.group(1)))):
            clean = re.split(r"[#:]", path)[0].rstrip("/")
            if "<" in clean or "..." in clean or "*" in clean:
                continue
            if not os.path.exists(os.path.join(root, clean)):
                warnings.append("%s: Monorepo map names '%s', which does not exist (yet)" % (a, clean))
    if root_text is not None and a not in root_text:
        problems.append("%s: not listed in the root CLAUDE.md" % a)

for m_ in mods:
    text = read(m_)
    if text is None:
        problems.append("%s: CLAUDE.md is missing" % m_)
    else:
        for h in MOD:
            if h not in text:
                problems.append("%s: CLAUDE.md lacks section '%s'" % (m_, h))
    if root_text is not None and m_ not in root_text:
        problems.append("%s: not listed in the root CLAUDE.md module map" % m_)

print("%d app/service map(s) and %d module(s) checked" % (len(apps), len(mods)))
for w in warnings:
    print("WARN:", w)
for p in problems:
    print("PROBLEM:", p)
sys.exit(1 if problems else 0)
