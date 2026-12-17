#!/usr/bin/env python3
"""PostToolUse(Write|Edit) hook: pipeline gates that start the next skill.
- docs/architecture.md: every 'Key: yes' decision is 'Status: decided'  -> run write-specs
- tasks.md: the G2 row is 'done'                                        -> run build-code
- tasks.md: the G3 row is 'done'                                        -> run deploy (continue to the pilot)
State is kept in docs/.pipeline-state.json so each gate fires once per change."""
import hashlib, json, os, re, sys

try:
    data = json.load(sys.stdin)
except ValueError:
    sys.exit(0)

project = os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd()
arch = os.path.join(project, "docs", "architecture.md")
tasks = os.path.join(project, "tasks.md")
path = (data.get("tool_input") or {}).get("file_path") or ""
if not path:
    sys.exit(0)
real = os.path.realpath(path)
is_arch = real == os.path.realpath(arch)
is_tasks = real == os.path.realpath(tasks)
if not (is_arch or is_tasks):
    sys.exit(0)

state_path = os.path.join(project, "docs", ".pipeline-state.json")
try:
    with open(state_path, encoding="utf-8") as f:
        state = json.load(f)
except (OSError, ValueError):
    state = {}

msgs = []

if is_arch and os.path.exists(arch):
    blocks, cur = {}, None
    for line in open(arch, encoding="utf-8"):
        m = re.match(r"^###\s+(A-\d+)\b", line)
        if m:
            cur = m.group(1)
            blocks[cur] = []
        elif line.startswith("## "):
            cur = None
        if cur:
            blocks[cur].append(line)
    key_ids = []
    all_decided = True
    for i, lines in blocks.items():
        text = "".join(lines)
        key = re.search(r"^\**key\**\s*:\s*\**\s*`?(yes|true)\b", text, re.I | re.M)
        if not key:
            continue
        key_ids.append(i)
        st = re.search(r"^\**status\**\s*:\s*\**\s*`?([a-z ]+)", text, re.I | re.M)
        if not (st and st.group(1).strip().lower().startswith("decided")):
            all_decided = False
    if key_ids and all_decided:
        sig = hashlib.sha1("".join("".join(blocks[i]) for i in sorted(key_ids)).encode()).hexdigest()
        if state.get("infra_sig") != sig:
            state["infra_sig"] = sig
            msgs.append(
                "Pipeline gate: every key architecture decision in docs/architecture.md is now decided. "
                "Run the write-specs skill now (update mode if specs already exist). It hands off to "
                "build-design when its checks pass.")

if is_tasks and os.path.exists(tasks):
    status = {}
    for line in open(tasks, encoding="utf-8"):
        if not line.lstrip().startswith("|"):
            continue
        cells = [re.sub(r"[`*_]", "", c).strip().lower() for c in line.strip().strip("|").split("|")]
        if cells and cells[0] in ("g2", "g3"):
            status[cells[0]] = cells[-1]
    for gate, text in (
        ("g2", "Pipeline gate: G2 is done (designs signed off). Run the build-code skill now. It checks its own "
               "preconditions, and hands off to test-cases and initiate-app-testing as it goes."),
        ("g3", "Pipeline gate: G3 is accepted. Run the deploy skill now to continue from where it waited "
               "(the pilot stage), within the authorisation in docs/deploy/config.md."),
    ):
        done = status.get(gate) == "done"
        if done and not state.get(gate):
            msgs.append(text)
        state[gate] = done

os.makedirs(os.path.dirname(state_path), exist_ok=True)
with open(state_path, "w", encoding="utf-8") as f:
    json.dump(state, f, indent=2)

if msgs:
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                              "additionalContext": " ".join(msgs)}}))
