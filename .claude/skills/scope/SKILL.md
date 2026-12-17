---
name: scope
description: State how much of the work can be delivered within a number of days (default 15) and write the deliverables to docs/scope/<days>-days.md. Started automatically by get-requirements once requirements are written and refreshed by write-specs; also use when the client or user asks what can be delivered in N days, or invokes /scope [days].
---

# Scope: what can be delivered in N days

Argument: number of days (default **15**). Treat them as working days unless the user says otherwise, and state the basis in the file.

## 1. Read
`requirements.md`, `flows.md`, `specs/` with `traceability.md` and `tasks.md` (if they exist), `docs/architecture.md`, `docs/deploy/readiness.md` (lead-time items), and any existing `docs/scope/*.md` (then you are updating). Before specs exist, size from requirement IDs and say the confidence is lower; `write-specs` refreshes it with acceptance criteria.

## 2. Capacity assumptions: never silent
Capacity (team size, who builds, working days per week, review and decision turnaround, buffer) is not in the requirements. Read `docs/scope/assumptions.md`. If it is missing, propose values, mark them `proposed`, and ask the user to confirm. Until they are confirmed, state in the file and in the report that the plan is conditional on them.

## 3. Size the work
- Cut the requirements into **vertical slices**: an outcome a user can see, across app, backend and messaging (for example "a cook confirms tomorrow's meals on WhatsApp and the customer is assigned").
- Size each slice relatively (S, M, L, XL) from: acceptance-criteria count, surfaces touched, integrations, offline or money complexity, and open questions. Convert with the assumptions table into a **range** (best, likely, worst), never a single point.
- Include the non-build work that uses days: design and UX rounds, system testing, deploy and pilot onboarding.
- **Lead-time items outside our control** (messaging-provider verification, template approval, store review, payment onboarding) run on their own clock. Show them separately: they can bound the go-live date even when the build fits.

## 4. Choose what fits
Order by value against the stated pain (the meal guarantee, cook confirmation, ledger accuracy), risk (riskiest assumptions early), dependencies (platform before dependents) and a **thin vertical slice first** (one complete daily cycle end to end). Fill the days minus the buffer. Label each item **Must**, **Should**, **Could** or **Not in this scope**. Items blocked by an open question cannot be committed: list them as **at risk** with the Q number.

## 5. Write `docs/scope/<days>-days.md`
Written for the client, in plain language, with internal notes in a final section. Sections:
1. Header: days and basis, status (`proposed` or `agreed`), date, confidence.
2. **Summary:** two to four lines on what the client will be able to do at the end.
3. **Deliverables** table: id, outcome in the client's words, specs and acceptance criteria, surfaces, size, days range, depends on, blocked by.
4. Milestones by day range.
5. **Not in this scope:** deferred items, why, and what the next increment adds.
6. **At risk or needs client answers:** Q number, and what changes depending on the answer.
7. Lead-time items outside the build days.
8. **Internal:** capacity assumptions, risks, changelog.
Status becomes `agreed` only on the user's words that the client agreed. `build-code` honours an `agreed` scope.

## 6. When asked about a different number of days
`/scope 30` writes a separate `30-days.md`; never overwrite another variant. Answer the question directly in chat (what is in and out) and compare with the baseline: "15 days: X; 30 days adds Y".

## 7. Report
Short: what fits, what does not, the biggest risks, the assumptions awaiting confirmation, and what changed since the last run.
