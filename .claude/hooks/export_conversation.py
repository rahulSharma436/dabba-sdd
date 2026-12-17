#!/usr/bin/env python3
"""Export a session transcript to ./conversations/1.txt, 2.txt, ... (SessionEnd hook, or --latest via skill)."""
import json, os, re, sys

# Modes: stdin JSON from a SessionEnd hook (default), or "--latest" for the on-demand skill.
project = os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
if "--latest" in sys.argv:
    d = os.path.expanduser("~/.claude/projects/" + re.sub(r"[^A-Za-z0-9]", "-", project))
    files = [os.path.join(d, f) for f in os.listdir(d) if f.endswith(".jsonl")] if os.path.isdir(d) else []
    src = max(files, key=os.path.getmtime) if files else None
else:
    data = json.load(sys.stdin)
    src = data.get("transcript_path")
    project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or project
if not src or not os.path.exists(src):
    sys.exit(0)

out_dir = os.path.join(project, "conversations")
os.makedirs(out_dir, exist_ok=True)

def text_of(content):
    if isinstance(content, str):
        return content
    parts = []
    for b in content or []:
        if not isinstance(b, dict):
            continue
        if b.get("type") == "text":
            parts.append(b.get("text", ""))
        elif b.get("type") == "tool_use":
            parts.append("[tool: %s]" % b.get("name"))
    return "\n".join(p for p in parts if p)

lines, first_ts = [], None
with open(src, encoding="utf-8") as f:
    for raw in f:
        try:
            e = json.loads(raw)
        except ValueError:
            continue
        role = e.get("type")
        if role not in ("user", "assistant") or e.get("isMeta"):
            continue
        t = text_of((e.get("message") or {}).get("content")).strip()
        if not t or t.startswith("<system-reminder>"):
            continue
        ts = e.get("timestamp", "")
        first_ts = first_ts or ts
        lines.append("[%s] %s:\n%s\n" % (ts, role.upper(), t))

if lines:
    sid = os.path.splitext(os.path.basename(src))[0]
    marker = "Session: " + sid
    nums, mine = [], None
    for name in os.listdir(out_dir):
        m = re.fullmatch(r"(\d+)\.txt", name)
        if not m:
            continue
        n = int(m.group(1))
        nums.append(n)
        with open(os.path.join(out_dir, name), encoding="utf-8") as f:
            if f.readline().strip() == marker:
                mine = n
    n = mine or (max(nums, default=0) + 1)
    path = os.path.join(out_dir, "%d.txt" % n)
    with open(path, "w", encoding="utf-8") as o:
        o.write(marker + "\n\n" + "\n".join(lines))
    print(path)
