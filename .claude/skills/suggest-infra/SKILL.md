---
name: suggest-infra
description: Read requirements.md, work out which requirements drive infrastructure and architecture choices, recommend the best-fit options with trade-offs, and write or update docs/architecture.md as requirements evolve. Started automatically at the end of get-requirements; also use when the user asks about infrastructure, hosting, stack or architecture choices, or invokes /suggest-infra.
---

# Suggest infrastructure from requirements

Goal: keep `docs/architecture.md` a living, reasoned set of **proposals** that always matches the current requirements. You recommend; **only the user decides**. Never mark a decision `decided` yourself.

## 1. Read
`requirements.md` (including the call log and changelog), `docs/architecture.md` if it exists, and `flows.md` and `specs/` if they exist. If this is a follow-up run, first work out what changed in the requirements since the last architecture changelog entry and reassess only the decisions it touches.

## 2. Extract the drivers
List what in the requirements pushes the infrastructure, each with its requirement IDs and a tag: **[S]** stated, **[I]** inferred, **unknown**. Look for: scale (users, providers, orders per day, peaks), time-critical deadlines (a daily SLA, cut-offs), timed or scheduled work, offline needs and device limits (low-end phones, own devices), channels (mobile, web, WhatsApp or other messaging), money correctness and audit, data sensitivity and compliance, languages, integrations (payments, messaging, maps), real-time needs (alerts, live views), media (photos), location or routing, budget, team skills and timeline. Every **unknown** driver becomes an open infra question (`IQ-n`). Say which ones the client must answer.

## 3. Decide what needs deciding
Cover these areas, skipping any the requirements do not touch (and say why): architecture style; **repo structure and monorepo tooling** (layout, workspace and build tool, boundary enforcement, shared contracts, ownership, per-deployable release; see the build-code skill's `templates/repo-layout.md`); hosting, cloud and region; compute and runtime; database(s) and consistency needs; background jobs and scheduler; messaging provider and webhook handling; mobile approach and offline storage or sync; web front end; authentication; push notifications; file or object storage; maps, geo and routing; payments; observability (logs, metrics, alerts); environments, CI/CD and secrets; backups and recovery; security and compliance; cost envelope; scaling plan.

## 4. For each decision write
**Use this exact format**, because a hook parses it: a heading `### A-<n> <title>`, then two lines `Status: proposed` (or `decided`, `superseded`, `needs review`) and `Key: yes` or `Key: no`. Mark `Key: yes` for the decisions that gate the build: architecture style, monorepo layout and tooling, hosting and region, database, background jobs, messaging provider, mobile approach, environments and CI/CD. When the user approves a decision, set `Status: decided` and add a line `Approved: "<their words>", <date>`. **When every `Key: yes` decision is `decided`, a pipeline hook starts the `write-specs` skill automatically**, so only record `decided` on the user's explicit approval.

`A-<n>` id; title; **status** (as above) (`proposed`, `decided`, `superseded`, or `needs review`); the drivers it answers; 2-3 options with honest trade-offs; a **recommendation and why**; **reversibility** (easy or hard to change later); **what would change the recommendation** (a trigger such as a scale number or client answer); a qualitative cost note.
- **Right-size.** Recommend the simplest option that meets the stated drivers, and justify any extra complexity with a requirement ID. Put anything that only matters at larger scale in a "Deferred" list with its revisit trigger.
- **Hard-to-reverse decisions first** (database, cloud and region, architecture style, messaging provider).
- **Do not invent facts.** Vendor prices, limits and features change. If you state one, verify it with a web search and cite the source, or mark it `unverified`. Never invent numbers; use qualitative cost notes unless verified.

## 5. Write or merge `docs/architecture.md`
Structure: title; a **Drivers** table; the **Decisions** (as above); **Open infra questions** (`IQ-n`); **Deferred**; **Risks**; **Changelog** (one entry per run: what changed and why, with the requirement change that caused it).
Merge rules:
- IDs (`A-n`, `IQ-n`) are stable; never renumber or delete. Replace a superseded decision's status and link its successor.
- A `decided` decision is **never changed** by this skill. If new requirements contradict it, set it to `needs review`, explain, and tell the user.
- Update recommendations when a driver changed (e.g. the scale question was answered), and note it in the changelog.
- Anything the client must answer goes in chat. Add it to `requirements.md` only by the next free Q number.

## 6. Report
Short: the main drivers found; decisions proposed or changed, hard-to-reverse ones first; open infra questions; anything `needs review`. Ask the user to approve decisions (they can approve all, some, or change them). When they do, record their approval in the file: status `decided`, with their words and the date.
Downstream: `build-code` needs the key decisions `decided` before it scaffolds code, and the later deploy and system-testing stages use the environment decisions.
