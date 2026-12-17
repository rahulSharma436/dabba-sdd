---
name: build-code
description: Build the code module by module from specs/ and tasks.md. Modularises the build tasks, scaffolds folders, writes a CLAUDE.md per module (the context tree), then builds one task at a time with tests tied to acceptance criteria. Use when the user asks to start the build, build a task or module, or invokes /build-code [task id or module].
---

# Build code, module by module

Argument: a task id (B-2), a module name, or nothing (take the next unblocked task in dependency order).
Normally started automatically by the pipeline hook when G2 is recorded as `done` in `tasks.md`; it can also be run by hand.
Goal: modular, debuggable code where each module has one job, a small public interface and its own `CLAUDE.md`.

## 0. Preconditions (check them, do not assume)
- **Gate.** `tasks.md` shows G2 passed for the surfaces the task touches. If not, say what is missing and stop (the user can override explicitly).
- **Blockers.** A build task marked `blocked` by an open question is not built. List it with its Q number and move on to the next unblocked task. Never invent a business rule to unblock it; placeholder values (times, percentages) go in config and are recorded in the module's CLAUDE.md.
- **Scope.** If `docs/scope/` has a scope with status `agreed`, build only the tasks it contains and treat the rest as deferred. A `proposed` scope does not restrict the build.
- **Stack.** `docs/architecture.md` (kept current by `suggest-infra`) must exist with the key decisions marked `decided` by the user: architecture style, monorepo layout and tooling, hosting and region, database, background jobs, messaging provider, mobile approach, environments. If any is still `proposed` or the file is missing, show the shortlist, ask the user to approve once, and record their approval in the file. Do not scaffold before that. Decisions marked `needs review` are asked again.

## 1. Modularise (first run; update later)
- Map the build tasks to modules, one per spec capability, so code stays traceable to specs:

| Spec | Module |
|---|---|
| 000 | `backend/modules/platform` (+ shared packages) |
| 001 | `backend/modules/subscriptions` |
| 002 | `backend/modules/cook-availability` |
| 003 | `backend/modules/fallback` |
| 004 | `backend/modules/delivery` |
| 005 | `backend/modules/incidents` |
| 006 | `backend/modules/ledger` |
| 007 | `backend/modules/ops` |
| 008 | `backend/modules/trials-ratings` |

  Apps: `apps/customer-app`, `apps/staff-app` (rider and ops roles as feature folders), `apps/admin-web`. The cook channel has no app: it is `cook-availability` plus `packages/whatsapp`. Shared code lives in `packages/<name>` (`offline-sync`, `whatsapp`, `i18n`, `audit`, `design-tokens`), created only when a second module needs it.
- **Repo architecture first.** Read `templates/repo-layout.md`. `docs/architecture.md` must hold a `decided` monorepo decision (layout, workspace and build tool, boundary enforcement, ownership, per-deployable release). If not, propose it there and ask the user to approve it together with the stack.
- Define the **dependency graph** (who may call whom, no cycles) and the build order from it (platform, then ledger, then the rest).
- Split each `B-n` task in `tasks.md` into **sub-tasks** `B-n.m`, each small enough for one focused pass and each listing the ACs it satisfies. Update `specs/traceability.md` with them.

## 2. Scaffold
- Create each module folder from `templates/module-CLAUDE.md`, filling Purpose, Spec, ACs, Responsibilities (and what it is **not** responsible for), planned Public interface, Depends on, Data owned, Invariants and the open questions. Add empty `src/` and `tests/`.
- Create the **app root map** for each app and for the backend from `templates/app-CLAUDE.md` (`apps/<app>/CLAUDE.md`, `backend/CLAUDE.md`): purpose and roles, the monorepo map as seen from there (which modules, packages, specs and designs it uses), boundaries and how they are enforced, commands, and where to look. Set up the enforcement of the dependency rules in the chosen tooling.
- Create the root `CLAUDE.md` from `templates/root-CLAUDE.md`: the module map table, dependency rules, commands. Keep it short, because it is loaded every session.
- Run `python3 -I .claude/skills/build-code/scripts/check_context_map.py .` and fix any problem it reports.

## 3. Build loop (one sub-task at a time)
1. **Load only what the task needs:** root CLAUDE.md, the app's or backend's root map when working inside one, the module's CLAUDE.md, its spec file and ACs, the design for the surface. Do not read other modules' source; use their CLAUDE.md public interface.
2. **Define the interface first** (types, API schema or events) in the module's public interface file, and record it in its CLAUDE.md.
3. **Write tests from the ACs** first or alongside. Test names carry the AC id (e.g. `AC2.3_confirm_adds_cook_to_available_list`).
4. **Implement** with the modularity rules below. Run the tests until green.
5. **Close out:** update the module's CLAUDE.md (interface, invariants, layout, change log), the root map row (status, dependencies), the `tasks.md` row (done), and the traceability row (AC -> test). Re-run the context-map check.
6. **Module complete -> tests.** When the last sub-task of a module is done, **invoke the `test-cases` skill with the Skill tool for that module** before starting anything that depends on it. A dependent module is not started until the module's tests pass or their failures are escalated.
Continue to the next unblocked sub-task. Stop and report when a test cannot be made green, a spec is ambiguous or contradicts a design, or the next task is blocked.

## Modularity rules
- **One job per module and per file.** Soft limit ~300 lines per file. Name files by what they do.
- **Public interface in one place.** Other modules import only that. Never reach into another module's internals or tables.
- **One-way dependencies, no cycles.** Cross-module reactions use events (e.g. an incident accepted -> ledger entry), not direct calls back.
- **Domain logic is pure** (state machines, money, candidate selection), separate from I/O, so it is unit-testable. Examples: the cook confirmation state machine, the fallback candidate filter, the payout formula.
- **Spec invariants are enforced in code and in tests:** ledger append-only, capacity never exceeded, unconfirmed cooks never assigned, no message in a guessed language.
- **Time comes from an injectable clock,** never the system clock directly, so system tests can simulate the T1-T6 times.
- **Placeholders live in config** (T1-T5, assignment ceiling, thresholds), never hard-coded.
- **Idempotency** for offline uploads and WhatsApp webhooks. **Money** as integer minor units.
- **No secrets in code.** No premature abstractions: extract to a package only when a second module needs it.
- A behaviour change goes to the spec first, then tasks, then code. If code reveals a spec gap, report it instead of deciding.

## 4. Done criteria for a sub-task (and for a module)
Tests for its ACs pass, the interface is documented, the module CLAUDE.md and root map are current, the check script passes, and `tasks.md` and `specs/traceability.md` are updated. A **module** is done when all its sub-tasks are done and `test-cases` has run on it.

## 5. Report
Short summary per module finished: what was built, ACs now covered, tests run and their result, tasks left or blocked (with Q numbers), and any spec gaps found. Say what you did not test.

## 6. Last call: system testing
When every **unblocked** module is built and its module tests pass (each has a `tests/HANDOFF.md`), the last call is to **invoke the `initiate-app-testing` skill with the Skill tool**. It tests all the modules together, using the modules' CLAUDE.md files and the handoffs. Blocked modules are listed as out of scope for that run. If any built module lacks a handoff or has failing tests, do not make the call: report why.
