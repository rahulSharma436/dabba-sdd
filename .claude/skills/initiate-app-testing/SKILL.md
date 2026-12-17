---
name: initiate-app-testing
description: Run system-level testing across all built modules, using every module's CLAUDE.md and the handoff from the module-level test-cases skill. Started by build-code as its last call once all unblocked modules are built and their module tests pass; also use when the user asks for full app, end-to-end or system testing, or invokes /initiate-app-testing.
---

# System testing across modules

This is Stage 6 (full testing, tasks T-2 to T-8). Module tests already prove each module alone. This skill proves the modules work **together**, against the real flows, and reports for gate G3. Gate G3 (accepting the test report) belongs to the user: never pass it.

## 0. Preconditions
- Every built module has passing module tests and a `tests/HANDOFF.md` (written by `test-cases`). A module without a handoff is sent back to `test-cases` first.
- `python3 -I .claude/skills/build-code/scripts/check_context_map.py .` passes.
- `docs/architecture.md` says how to start a test environment (database, services). If it does not, ask the user once; do not invent it.
- List the modules that are **not built** (blocked by open questions). They are out of scope for this run, and the report says so.

## 1. Build the system context
Read: root `CLAUDE.md`, **every module's `CLAUDE.md`**, **every `HANDOFF.md`**, `flows.md`, the specs, `specs/traceability.md`, `requirements.md` (for scale and non-functional needs), and `tasks.md` (T-2 to T-8). From these, build:
- the **seam map**: every dependency edge between modules, with its contract (interface or event), and which fakes the module tests used for it;
- the **assumptions to verify**: each handoff lists what the module's fakes assumed about the other side. Those assumptions are your first suspects;
- the **cross-module invariants** (the ones no single module can prove).

## 2. Plan
Write `docs/testing/system-test-plan.md` and keep it current. Table: `ID | Priority | Task (T-n) | Scenario | Modules involved | Data and clock | Pass criteria | Status`. Prioritise by business harm: **P1** money, the meal guarantee, the hard confirmation gate.
- **Seam tests.** For each edge, a test with both real modules (and a real test database) that checks the contract, payload shape, ordering and idempotency, and the handoff assumptions.
- **Flow scenarios** from `flows.md`, end to end through the real modules (T-2, T-3, T-4, T-6). At least: the daily cycle (confirm -> assign -> pickup -> drop -> box return); a cook who does not confirm -> fallback -> customer told; no candidate cook -> credit and ledger entry; skip before and after the cut-off; offline rider sync with duplicates; incident -> fault proposal -> compensation -> deduction from the cook's payout -> ledger; month-end reconciliation; trial abuse; a cook's language on every message; every role's permissions end to end; an undelivered critical WhatsApp message -> ops alert.
- **Cross-module invariants** (P1): the money tallies to the rupee across subscriptions, delivery, incidents and the ledger; every paid, eligible meal is either delivered or credited; capacity is never exceeded even through skips and fallback together; an unconfirmed cook is never assigned, including by fallback; every state change has an audit record.
- **Messaging** (T-5): templates in every configured language, no guessed language, the 24-hour window, undelivered and failed sends, through the provider's sandbox or a recorded stub at the boundary.
- **Load** (T-7): launch scale, run both readings of the open scale question (15 and 50 cooks, 2,000 subscribers), including every cook replying at the confirmation deadline at once. No performance targets were given: **record measured baselines** and ask the user for targets, do not invent them.
- **Resilience:** a dependency down (messaging, payments), a crash midway then retry, data consistent afterwards.
- **Security basics:** role boundaries, injection on inputs, secrets not in code or logs.
- **UAT** (T-8): write `docs/testing/uat-script.md` for Ops and Finance to run on pilot data. You cannot run it: mark it as the user's.

## 3. Write and run
- System tests go in `tests/system/`, using the stack from `docs/architecture.md`. Time comes from a **controllable clock** so T1-T6 can be simulated without waiting; seed realistic data (Indian phone numbers, rupees in minor units, real cook and customer cases) with small builders.
- External systems (WhatsApp, payments) are faked or sandboxed at the boundary only. Everything inside is real.
- Run the suites, then the load and resilience runs. Collect the results.

## 4. Triage with the context map
For each failure, use the module `CLAUDE.md` files to find which module owns the broken rule, then classify it: **integration bug** (contract mismatch), **module bug**, **wrong handoff assumption**, **spec gap or contradiction**, or **test environment issue**.
- Bugs: invoke the `debug-code` skill with the failing system test as the symptom (two rounds per failure), then re-run the touched module's tests and the whole system suite (regression).
- Wrong handoff assumption: fix the fake and the handoff, and record it in that module's Debugging notes.
- Spec gaps and contradictions: do not decide. Mark the test `blocked` with the question and escalate.

## 5. Records and report
- Update `specs/traceability.md` with a system-level result per requirement or say why it is not covered, add the system-test commands to the root `CLAUDE.md`, and update the T-2 to T-8 rows in `tasks.md`.
- Write `docs/testing/test-report.md`: scenarios run, passed, failed and blocked; coverage by flow, by cross-module invariant and by requirement; measured performance numbers; defects found and fixed; escalations; **what was not tested** (real devices and low-end phones, real approved WhatsApp templates and numbers, real payments, real users and the UAT) and the manual steps still owed.
- Give the user a short summary and a recommendation for G3. G3 is theirs: never mark it.
- **Last call:** if every P1 test passes and no blocking escalation is open, **invoke the `deploy` skill with the Skill tool**. It runs preflight, build and staging automatically and reaches the pilot only once G3 is accepted (or pre-authorised in its config). If any P1 test fails or a blocking escalation is open, do not call it: say why.
