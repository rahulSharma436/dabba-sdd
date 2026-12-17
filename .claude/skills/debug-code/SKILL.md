---
name: debug-code
description: Debug an issue using the project's context tree. Reads the root CLAUDE.md and every module CLAUDE.md, localises the problem to the likely modules, then finds the root cause and fixes it with a regression test. Use when the user reports a bug or failure, or invokes /debug-code <symptom>.
---

# Debug with the context map

Argument: the symptom (error text, wrong behaviour, a failing test, an order id).

## 1. Build the context
- Read the root `CLAUDE.md`, then **every module's `CLAUDE.md`** (find them under `apps/`, `backend/modules/`, `packages/`). Do not read source yet.
- From them, list the modules that could produce this symptom: by responsibility, public interface, data owned and dependencies. Note the invariants and the "Debugging notes" (past root causes, logs, likely failure points) of those modules.

## 2. Reproduce and localise
- Reproduce the failure, or write a failing test for it. If it cannot be reproduced, say so and ask for the missing detail.
- Follow the call or event path across module interfaces to the first place the data or behaviour goes wrong. Read only the source of the modules on that path.
- Check the invariants first, then compare behaviour with the spec and its acceptance criteria.

## 3. Root cause, fix, prove
- State the hypothesis, verify it (a test, a log, a minimal experiment), and name the root cause, not the symptom.
- Classify it: **code bug**, **spec gap or contradiction**, **config or placeholder value**, or **integration or data issue**. For a spec gap, do not silently change behaviour: report it and propose the spec change.
- Fix with the smallest change inside the owning module, through its public interface. Add a regression test named with the AC id.
- Run that module's tests and the tests of the modules that depend on it.

## 4. Leave the map better
- Add the root cause and how to spot it to the module's **Debugging notes** (latest first). Add any newly learned invariant to **Invariants**. Update the change log, and run `python3 -I .claude/skills/build-code/scripts/check_context_map.py .`.

## 5. Report
Symptom, root cause and its class, files changed, tests added and run, and what you did not verify.
