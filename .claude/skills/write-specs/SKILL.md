---
name: write-specs
description: Split requirements.md into specs (specs/NNN-*.md with testable acceptance criteria), a traceability matrix and the task board (tasks.md), then hand off to the build-design skill when they are complete. Use when the user asks to create, split, write or update specs and tasks from the requirements, or invokes /write-specs.
---

# Write specs and tasks from requirements

Inputs: `requirements.md` (required), plus `flows.md`, `specs/`, `tasks.md` and `designs/` if they exist. Read everything first. If specs already exist, you are in **update mode**: keep spec numbers, AC ids, task ids and task statuses stable, change only what the requirements changed, and say what you changed.

## 1. Flows
If `flows.md` is missing or older than `requirements.md`, write or update it: the journeys and system flows (daily cycle, skip/pause, fallback, delivery, incidents, money), with placeholders (T1, T2...) for times nobody has given and `?` marks tied to open questions.

## 2. Split into specs
- Group by **capability**, not by app, because flows cross apps. Keep `000-platform` for cross-cutting foundations (roles, auth, messaging integration, language, audit, offline sync).
- Every requirement ID lands in at least one spec. List any that don't (orphans) and either place them or ask.
- Each spec uses this format: title; `Status` and `Blocked by` (question numbers); `Covers` (requirement IDs); Summary; **Acceptance criteria** as `AC<spec>.<n>` in Given/When/Then, each testable; Out of scope; Open questions; Design needs (screens or messages).
- Unknown rules stay as `[?]` with their Q number. **Never invent a business rule** to make a criterion testable. A time, amount or percentage nobody gave is a placeholder or a question.
- Respect decisions in `requirements.md` (e.g. channel per user, hard gates).
- Write `specs/README.md`: the stages and gates of this project's SDD process, plus a table of specs with covered requirements, status and blockers.

## 3. Traceability
Write `specs/traceability.md`: one row per requirement ID -> spec -> acceptance criteria -> tasks. Any empty cell is a gap and must be reported.

## 4. Tasks
Write or update `tasks.md`, by stage: specs, design (one task per surface plus design basics), UX test and rework, build (one per spec, with `blocked` and the reason), full testing, deploy. Mark gates **G1** (user confirms designs), **G2** (revised designs signed off) and **G3** (test report accepted), which only the user passes. Every acceptance criterion maps to at least one task. Build tasks stay high-level until designs settle.

## 5. Check before handing off
- Every requirement ID is in a spec and every AC has a task.
- Every `[?]` has a Q number in `requirements.md`. Add missing questions there (next number, never renumber).
- No spec invents a rule.
Report coverage in chat: counts of specs, ACs, tasks, orphans, and the blocking questions by spec.

## 6. Hand off to build-design
First **invoke the `scope` skill** (update mode, same number of days): it can now size against the acceptance criteria.
If the checks pass (specs and tasks complete), **invoke the `build-design` skill with the Skill tool** to start the design tasks. Blocked specs do not stop design: their open questions show up as visible assumptions on the designs. If the checks fail, stop and report the gaps instead of handing off.

`build-code` is **not** called from here: it needs the designs signed off (G2). A pipeline hook starts it automatically when the user records G2 as `done` in `tasks.md`.

After `build-design` finishes it stops. Confirming a design (gate G1) is the user's call, and that starts the UX round through the design-gate hook.
