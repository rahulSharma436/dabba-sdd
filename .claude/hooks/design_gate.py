#!/usr/bin/env python3
"""PostToolUse(Write|Edit) hook. When a surface in designs/README.md becomes 'confirmed by user' (gate G1),
tell Claude to run the ux-test skill for it. Tracks state in designs/.gate-state.json so each
confirmation triggers exactly one UX round; re-confirming after rework triggers the next round."""
import json, os, re, sys

try:
    data = json.load(sys.stdin)
except ValueError:
    sys.exit(0)

project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
readme = os.path.join(project, "designs", "README.md")
path = (data.get("tool_input") or {}).get("file_path") or ""
if not path or os.path.realpath(path) != os.path.realpath(readme) or not os.path.exists(readme):
    sys.exit(0)

confirmed = set()
with open(readme, encoding="utf-8") as f:
    for line in f:
        if not line.lstrip().startswith("|"):
            continue
        cells = [re.sub(r"[`*_]", "", c).strip().lower() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2 and any(c.startswith("confirmed") for c in cells[1:]):
            confirmed.add(cells[0])

state_path = os.path.join(project, "designs", ".gate-state.json")
try:
    with open(state_path, encoding="utf-8") as f:
        state = json.load(f)
except (OSError, ValueError):
    state = {}
state.setdefault("confirmed", [])
state.setdefault("rounds", {})

new = sorted(confirmed - set(state["confirmed"]))
for s in new:
    state["rounds"][s] = state["rounds"].get(s, 0) + 1
state["confirmed"] = sorted(confirmed)
with open(state_path, "w", encoding="utf-8") as f:
    json.dump(state, f, indent=2)

if new:
    items = ", ".join("%s (UX round %d)" % (s, state["rounds"][s]) for s in new)
    msg = (
        "Design gate G1 passed: the user confirmed the design for: %s. "
        "Now run the ux-test skill (follow .claude/skills/ux-test/SKILL.md) for these surfaces: "
        "generate test cases from the designs, run the simulated walkthrough round, write designs/ux-report.md, "
        "then follow its rework loop automatically (hand findings to build-design, retest, up to the round cap) "
        "and tell the user where each design stands at the end. Do not mark gate G2. Also run the deploy skill in "
        "readiness mode to start or update the go-live readiness tracker (long-lead items)." % items
    )
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}))
