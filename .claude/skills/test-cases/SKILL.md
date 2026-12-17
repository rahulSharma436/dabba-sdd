---
name: test-cases
description: Design and write test cases for one finished module, using that module's CLAUDE.md, its spec and its purpose to decide what must be tested. Started automatically by build-code when a module's code is complete; also use when the user asks for tests for a module or invokes /test-cases <module>.
---

# Test cases for one module

Argument: a module name or path (e.g. `cook-availability`). Scope is **this module only**: unit tests and module-level integration tests through its public interface. Cross-module end-to-end flows belong to the full-testing stage, not here. Never read other modules' source; fake them at their public interface (documented in their CLAUDE.md).

## 1. Understand why the module exists
Read, in this order: the module's `CLAUDE.md` (purpose, responsibilities and what it is **not** responsible for, public interface, depends on, data owned, invariants, assumptions and open questions, debugging notes), its spec in `specs/` (all the ACs it covers), the requirements those ACs come from, the design for the surface it serves (and any UX findings about it), and `docs/architecture.md` for the test framework and commands. Then write down, in one or two lines, **what this module protects**: the business harm if it fails (a missed meal, wrong money, a lost cook, a message in the wrong language). The test plan is weighted by that.

## 2. Plan: derive the cases
Write `<module>/tests/TEST_PLAN.md`, a table: `ID | Priority | Source | Scenario | Type | Test (file::name) | Status`. Derive cases from each of these sources; skip a source that does not apply and say why:
- **Acceptance criteria.** Every AC gets at least one happy-path and one negative test, named with the AC id.
- **Invariants.** For each invariant (e.g. ledger append-only, capacity never exceeded, unconfirmed cooks never assigned), a test that **tries to break it**, including via the public interface in unexpected orders. Name them `INV-<n>`.
- **State machines.** Every legal transition, and every illegal one must be rejected (e.g. the cook confirmation states).
- **Boundaries.** Capacity n-1, n, n+1; times just before, at and after a cut-off (read the cut-off from config, never hard-code a guess); empty, one, many.
- **Failure modes.** Duplicate or replayed events (offline uploads, webhooks), partial failure midway, retries, concurrency (two cooks accept the same fallback; two skips at once), timeouts of a dependency, missing or invalid data.
- **Permissions.** Each role can do only what the spec allows through this module's interface.
- **Assumptions.** For each `[?]` value, a test parametrised by config (so the test survives the client's answer) plus one asserting the documented default.
- **Money and language,** where relevant: integer minor units, rounding, sums that must tally; templates and locale for each configured language, and no fallback to a guessed language.
- **Past bugs** listed in Debugging notes: one regression test each.
Priority: **P1** protects money, the meal guarantee or an invariant; **P2** other ACs; **P3** edge polish. Write P1 first.

## 3. Write the tests
- Review the tests `build-code` already wrote for this module. Keep them, extend them, do not duplicate them.
- Use the framework and layout from `docs/architecture.md`. Test names carry the AC or INV id. Use realistic data (Indian phone numbers, rupees as paise, real cook and customer scenarios) and small builders, not copy-pasted fixtures.
- Each test checks behaviour through the public interface, with one clear assertion of what matters. No tautologies, no asserting on internals, no test that depends on another.
- Faking dependencies: use the documented interface of the dependency, and keep the fake as simple as the interface allows.

## 4. Run and triage
Run the module's tests. For each failure decide:
- **Test is wrong:** fix the test.
- **Code bug** (the code breaks an AC or invariant): invoke the `debug-code` skill with the failing test as the symptom, then re-run. Allow two rounds.
- **Spec is ambiguous or contradicts itself or the design:** do not decide it. Mark the test `blocked` with the question and escalate.
For P1 invariant tests, confirm they can actually fail: if the stack has a mutation tool, use it, otherwise check by reading each assertion that a violating change would trip it. Never mutate the working tree.

## 5. Update the records
- The module's `CLAUDE.md`: **Run and test** (commands, what the suites cover), **Debugging notes** (fragile points found), change log.
- `specs/traceability.md`: AC -> test rows, and flag any AC with no test.
- `tasks.md`: the module's testing row, and the root `CLAUDE.md` map status (`tested`).
- Write **`<module>/tests/HANDOFF.md`** for the system-testing stage (`initiate-app-testing` reads it). Keep it short and factual:
  - the test command, result counts (pass, fail, blocked), and the config values used for placeholders;
  - **covered:** ACs and invariants with test ids;
  - **delegated to system level:** the cross-module behaviour this module cannot prove alone, with a scenario hint each;
  - **fakes and their assumptions:** for each dependency, how it was faked and what the fake assumes about the real thing (this is what system tests must verify);
  - **contracts:** events and calls in and out, payload shape, ordering and idempotency assumptions;
  - **fragile points** worth stress or concurrency testing, and any blocked tests with their questions.
- Run `python3 -I .claude/skills/build-code/scripts/check_context_map.py .`.

## 6. Report
Short: what the module protects, number of cases by priority and source, ACs and invariants covered (and any uncovered), pass/fail, bugs found and fixed through `debug-code`, escalations, and what these tests cannot cover (cross-module flows, real devices, real WhatsApp). The handoff is what the later system-testing stage builds on. Then return to `build-code`.
