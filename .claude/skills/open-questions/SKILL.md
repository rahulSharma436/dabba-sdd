---
name: open-questions
description: List the current gaps and open items, split into what the client must resolve and what is still unresolved on our side, from all project artifacts, and write docs/open-questions.md with a client-ready message. Run only when the user asks (no other skill starts it): what is open, what is blocked, what to ask the client, or /open-questions. It always rebuilds the list from the current files.
---

# Open questions and open items

Report only items that exist in the sources, each citing its source and id. Never invent a question. Nothing is sent to anyone: the user sends any message.

**Always current.** This skill is run by the user, not by the pipeline, so every run must reflect the files as they are *now*:
- Re-read every source in step 1 on each run. Never use `docs/open-questions.md` (or any earlier answer from this conversation) as a source: it is derived output, and it may be stale.
- Check that each item is still open at the source: a question under **Answered**, a decision now `decided`, a `[?]` no longer in the spec, a task no longer `blocked`, or a readiness item now done is **closed** and must not be listed.
- Compare with the previous `docs/open-questions.md` before overwriting it, and report what is **new since the last run** and what was **resolved since the last run**.
- Stamp the file with the date and time it was generated and the list of source files read, so a reader can see how fresh it is. If a source you would expect is missing, say so instead of silently skipping it.

## 1. Collect from every source that exists
- `requirements.md`: open questions (Blocking, Important, Parked), things that don't add up, and answers that have not yet reached the specs.
- `docs/architecture.md`: decisions not yet `decided`, `needs review`, and infra questions (`IQ-n`).
- `specs/`: every `[?]`; `flows.md` `?` marks; `specs/traceability.md` gaps.
- `designs/`: assumptions shown on designs; `designs/ux-findings.md` and `ux-report.md`: escalations, spec gaps, open S1 and S2.
- `tasks.md`: `blocked` tasks and their reasons; test reports and `HANDOFF.md` files: blocked tests.
- `docs/scope/`: items at risk. `docs/deploy/readiness.md` and `docs/deploy/failures/`: unmet items and unresolved failure packets. `docs/bugs/log.md`: needs-info, spec gaps, change requests.

## 2. Classify by owner
- **Client:** answers, decisions, approvals, data and access they must give.
- **Us (the user and team):** spec gaps to fix, infra decisions to approve, UX escalations, blocked work we can unblock ourselves, answers received but not yet applied to the specs.
- **Third party:** provider verification, template approval, store review, gateway onboarding.

## 3. Rank and describe
For each item: id and source, the question or item in plain words, **what it blocks** (which spec, task or stage), **how long it has been open** (from the call log, changelog or file dates), and a **proposed default** only if a source gives one. Sort by how much each item blocks, and call out the top five as the critical path.

## 4. Write `docs/open-questions.md`
Overwrite it each run (the changelog of requirements and architecture keeps history). Sections: generated-at stamp and sources read; summary counts; new and resolved since last run; **A. Waiting on the client**; **B. Open on our side**; **C. Waiting on third parties**; **D. Answered, not yet applied**; the critical path; and **a client-ready message**: the client's questions in plain language, numbered, grouped by topic, each with why we ask and what we will assume if there is no answer, ready for the user to review and send.

## 5. Report
Short, in chat: counts per owner, what is new and what was resolved since the last run, the critical path, and a pointer to the file. Offer to turn the client message into an email draft only if the user asks.
