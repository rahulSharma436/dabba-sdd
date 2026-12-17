---
name: build-design
description: Build designs (flows, screen inventory, low-fidelity clickable prototypes, WhatsApp conversation scripts) from requirements.md and the specs/ folder. Use when the user asks to create, build or update designs from the requirements/specs, or invokes /build-design. Optionally takes a surface name (customer, cook, rider, ops, admin) to design only that surface.
---

# Build design from requirements

Inputs: `requirements.md`, `specs/*.md`, `flows.md` in the project root. Read them all first. If an argument names a surface, design only that surface; otherwise do all of them, one at a time.

## Start with the design tasks
Read the Stage 3 (design) rows in `tasks.md` and work through them: set a row to `doing` when you start it and `done` when its design is written. With no argument, take the surfaces in order of risk: **cook** (WhatsApp, language and the confirmation gate), then **rider** (offline), then ops, customer and admin. This skill is usually started at the end of `write-specs`; the specs and `tasks.md` are then already in place, so do not rewrite them. If a design reveals a missing or wrong acceptance criterion, report it instead of editing the spec yourself.

## Rework mode (`rework <surface>`)
Started by the `ux-test` skill, with `designs/<surface>/rework-brief.md` as input.
- Change only what the listed findings require. Do not redesign what passed, and keep all decisions in `requirements.md` (hard gates, channel, language, offline).
- Do not edit specs. Do not touch the Status column in `designs/README.md`.
- If a fix needs a business rule that is not decided, keep the assumption visible on the design and mark the finding `not fixed: open question` instead of choosing.
- In the brief, record for every finding `fixed`, `partly fixed` or `not fixed`, with what changed and where. Add a line to the Rework log in `designs/README.md`.
- Re-open the revised prototype and click through the changed flows. Then stop and return to `ux-test`, which runs the next round.

## Surfaces
| Surface | Form | Specs |
|---|---|---|
| customer | Mobile app | 001, 005, 008 |
| cook | WhatsApp conversations (not an app) | 002, 003, 006 |
| rider | Staff app, rider role | 004 |
| ops | Staff app, ops role (alerts-first) | 003, 005, 007 |
| admin | Desktop web | 006 |

## Rules
- **Traceability.** Every screen or message lists the acceptance criteria (AC ids) it serves. Every AC with a design need must be covered, and uncovered ones are listed at the end.
- **Never settle an open question silently.** Where a spec has a `[?]`, show the assumption on the design itself as a visible "Assumption: ..." note, and add it to the surface's assumptions list. If the answer would change the layout a lot, show both variants.
- **Respect the decisions.** Cooks use WhatsApp in their device language, with a confirmation that is a hard gate. Riders use their own phones, so low-end Android and offline-first. Ops is mobile and alerts-first. Finance is web.
- **Design the bad states**, not only the happy path: offline, unsynced, no confirmation, no fallback found, wrong language, failed message, empty lists.
- Keep it low fidelity: this is for UX testing, not for brand polish. Use plain, high-contrast layouts and real-looking sample data. Do not apply any company brand unless the user provides one.

## Outputs (under `designs/`)
For each surface, in `designs/<surface>/`:
1. `README.md`: users and goals, **screen inventory** (or message inventory for cook), the **flows** as step lists (reuse `flows.md` numbering), which ACs each screen serves, the assumptions list, and the states to check.
2. Customer, rider, ops and admin: a clickable low-fidelity prototype, `prototype.html` (single self-contained file, no external assets). Phone-size frame for the mobile surfaces, desktop layout for admin. Include a way to jump between the screens and to switch to the error and offline states.
3. Cook: `conversations.md` with each WhatsApp exchange written as a chat script (template text, buttons, replies, failure branches). Write text in English, mark every string that needs translation, and give the list of languages as an open question (Q8). Do not machine-translate into other languages without saying so.

Also create or update `designs/README.md`: a table with exactly the columns `Surface | Files | Status`, one row per surface, where the first cell is the surface name (customer, cook, rider, ops, admin) and Status is `draft` or `confirmed by user`; below it, the assumptions that need client answers. Keep that table format, because the design-gate hook parses it.

**Only the user can set a surface to `confirmed by user`**, and only when they say so in plain words. Writing that status is what triggers the first UX round (the hook tells Claude to run the ux-test skill). Reworks that follow from UX findings run automatically inside the ux-test loop and **leave the Status column untouched**; record them in a "Rework log" section below the table instead.

## After building
1. Open the prototypes yourself and click through the main flows to catch broken screens. Say what you did and did not check.
2. Print a short summary: what was built, the assumptions the user must confirm, and the ACs left uncovered.
3. **Stop.** Do not mark any design confirmed. The user confirms designs (gate G1), and that starts the UX round through the `ux-test` skill.
