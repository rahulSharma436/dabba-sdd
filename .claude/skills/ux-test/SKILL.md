---
name: ux-test
description: Create UX test cases from the confirmed designs in designs/, run a simulated UX testing round on them, log findings, and report where each design stands and automatically rework them with build-design until the design is ready or the loop has to escalate. Use when a design surface has just been confirmed (the design-gate hook says "Design gate G1 passed"), or when the user asks for UX testing, a UX review, or a UX round, or invokes /ux-test. Optionally takes surface names (customer, cook, rider, ops, admin).
---

# UX test round

Run this for the surfaces named in the hook message or the argument. If neither names a surface, use every surface marked `confirmed by user` in `designs/README.md` that has no report for its current round. Read the round number from `designs/.gate-state.json` (`rounds.<surface>`).

**Be honest about what this is.** This is a *simulated* round: an expert walkthrough of the designs, with every test case run against the prototype or script by me. It catches structural, flow and state problems early and cheaply. It does **not** replace testing with real cooks, riders, Ops and customers, especially for language, literacy and the WhatsApp experience. Say so in the report and produce the real-user kit (step 5).

## Inputs
`designs/<surface>/` (README, prototype.html or conversations.md), `specs/*.md` (acceptance criteria and open questions), `flows.md`, `requirements.md`. Read them first.

## 1. Generate test cases
Write `designs/<surface>/ux-tests.md` (for round 2 and later, add a new section and keep the old cases). Each case:
- **ID** `UX-<surface>-<nn>`, **persona**, **task** (a goal, not a click path), **starting state**, **steps**, **success criteria** (completes unaided, within N taps or an agreed time, no wrong action), **AC ids covered**, **priority**.

Personas come from the transcript: a home cook with low tech comfort using WhatsApp in her own language; a rider in a no-network basement on a low-end personal phone; an Ops person reacting to an alert in seconds; Finance reconciling at month end; an office customer skipping tomorrow's lunch.

Coverage rules (list what is not covered at the end):
- Every acceptance criterion that has a design need has at least one case.
- Every bad state in the design: offline and unsynced, no confirmation, no fallback found, failed or undelivered message, wrong or missing language, empty and error states.
- Every **assumption** on the design (the `[?]` items): one case that tests whether the assumption holds, written as a question to ask a real user.
- Hard gates: a cook who has not confirmed must be clearly not assignable, and nothing in the design should let a path around it.
- Accessibility and device checks: tap targets (at least 44 px), contrast, text size, long translated strings, one-hand use, slow network.

## 2. Run the round
Walk every case against the design.
- For HTML prototypes, open them in a browser tool if one is available and click through the real flows, including the state switches. If no browser tool is available, read the HTML and trace the flow, and say that you could not click through it.
- For each step ask: Will the user know what to do? Can they find the control? Do they understand the feedback? What happens on a mistake? Can they recover?
- Also run a heuristic pass (visibility of status, match to the user's world, error prevention, recovery, consistency, minimal memory load) and a mechanical pass (dead ends, missing back, unreachable screens, missing states, tiny targets, low contrast).
- Mark each case `pass`, `concern` or `fail`, with the evidence (screen, step, what happened).

## 3. Log findings
Append a `## Round <n>: <date>` section to `designs/ux-findings.md`. Each finding: **ID**, surface, test case, **severity**, what happens, evidence, recommendation, and its **type**.
- Severity: **S1** blocks the task or can cause a missed meal or wrong money; **S2** major friction or a likely error; **S3** minor polish.
- Type: `design flaw`, `spec gap` (the spec is silent or wrong, so it needs updating before more design), or `open question` (needs the client, with its Q number).

## 4. Report where we stand
Write `designs/ux-report.md` (replace the report for these surfaces, keep a short history). Per surface:
- **Verdict**: `ready for sign-off` (no S1, S2 either resolved or accepted), `rework needed`, or `blocked by open question`.
- Counts by severity, the top issues in plain words, the test cases that passed, the assumptions still unvalidated, and what this simulated round could not cover.
- A **proposed rework list** with a rough effort for each item and which spec or design file it touches.

## 5. Real-user kit
If it does not exist yet, create `designs/real-user-test-kit.md`: for each surface, who to recruit (2-3 cooks tested in their own WhatsApp language, riders including a no-network run, Ops, Finance, a few customers), a short moderator script, the tasks from the highest-priority cases, what to observe, and a one-page consent note. This is what the team runs next.

## 6. Rework loop (automatic, no user approval)
After reporting a round, decide what is fixable by redesign. Fixable: findings of type `design flaw`, severity S1 and S2 (S3 too when cheap). **Not fixable by redesign** (escalate, do not guess): `spec gap` and `open question`.

1. Write `designs/<surface>/rework-brief.md`: the findings to fix (id, severity, evidence, recommendation, files, ACs), the escalated findings with the reason, and the constraints for the designer: keep every decision in `requirements.md` (e.g. cook confirmation is a hard gate, WhatsApp in the cook's language, offline-first rider), do not edit the specs, do not change the Status column of `designs/README.md`.
2. Invoke the `build-design` skill with the Skill tool and the argument `rework <surface>`. It revises the design from the brief and records what it did per finding.
3. Run the next round on the revised design: **regression** (all earlier cases) plus new cases for what changed. Record the round number in `designs/.gate-state.json` (`rounds.<surface>`), because the gate hook only counts user confirmations.
4. Repeat from step 1 for the surface.

**Stop the loop** for a surface when any of these is true:
- the verdict is `ready for sign-off` (no S1, no fixable S2);
- **3 automatic rework rounds** have run (the default cap; the user can change it);
- no progress: the same findings come back, or a fix creates a new S1;
- only escalated findings remain (spec gaps or open questions).
Run surfaces independently. Never mark gate G2.

## 7. Report and stop
- Update the Stage 4 rows in `tasks.md`.
- Final report in chat, short: per surface, the rounds run, the verdict, counts by severity per round (so the trend is visible), what the loop fixed, and the **escalations that need the user or the client** (spec gaps, open questions, anything left at S1/S2) with the proposed decision for each.
- State what the simulated rounds could not cover and point to `designs/real-user-test-kit.md`.
- If a push-notification tool is available, send one line, such as "UX loop done: cook ready (2 rounds), rider blocked by Q10".
- Gate G2, the sign-off after a round with no open S1, is the user's. A spec gap goes to `write-specs` update mode only when the user says so.
