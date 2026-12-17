# Dabba: task board

Status: `todo` | `doing` | `done` | `blocked`. Gates (G1-G3) need your confirmation. Build tasks (stage 5) are high-level on purpose and get broken down after G2, once designs settle.

## Stage 1: Specs
| ID | Task | Spec | Status |
|---|---|---|---|
| S-1 | Split requirements into specs | all | done |
| S-2 | Get answers to the blocking questions (Q1-Q7, Q14-Q20) from the client | all | todo |
| S-3 | Review and sign off each spec | all | todo |
| S-5 | Pipeline hook: approving the key infra decisions starts `write-specs`; G2 done starts `build-code`; G3 done resumes `deploy` | all | done |
| S-4 | Keep infrastructure proposals current in `docs/architecture.md` (`suggest-infra`, runs after each `get-requirements`); 15 of 16 approved 2026-12-16, A-6 (WhatsApp provider) still proposed | all | doing |

## Stage 3: Design (stage 2, tasks, is this board)
| ID | Task | Spec | Status |
|---|---|---|---|
| D-1 | Create the `build-design` skill | - | done |
| D-2 | Design system basics (colours, type, components, language/RTL needs) | 000 | todo |
| D-3 | Customer app: discovery, subscribe, skip/pause/redirect, order status, report problem | 001, 005, 008 | done |
| D-4 | Cook WhatsApp conversations: menu flow, daily confirm, can't-cook, reminders, fallback offer, payout notice | 002, 003, 006 | done |
| D-5 | Staff app, rider: manifest, pickup, drop, offline states, box scan, shift, reception handover | 004 | done |
| D-6 | Staff app, ops: alerts inbox, live board, one-tap actions, incidents | 003, 005, 007 | done |
| D-7 | Admin web: ledger, payouts, reconciliation, refunds, configuration | 006 | done |
| **G1** | **You confirm the designs** | | todo |

## Stage 4: UX review and test, round 1
| ID | Task | Status |
|---|---|---|
| U-0 | Create the `ux-test` skill and the design-gate hook (confirming a surface starts a UX round automatically) | done |
| U-1 | Test cases generated from each confirmed design (`ux-test`) | todo |
| U-2a | Simulated walkthrough round by Claude, findings logged in `designs/ux-findings.md`, status in `designs/ux-report.md` | todo |
| U-2b | Real-user round with `designs/real-user-test-kit.md`: 2-3 cooks (WhatsApp, their language), riders (incl. no-network), Ops (Rahul's team), Finance (Shatakshi), a few customers | todo |
| U-3 | Automatic rework loop: `ux-test` -> `build-design` (rework) -> `ux-test`, max 3 rounds per surface, stops early when ready | todo |
| U-4 | Escalations reviewed by the user: spec gaps (via `write-specs` update), open questions (via the client) | todo |
| **G2** | **Revised designs signed off** | todo |

## Stage 5: Build (starts after G2; blocked specs stay blocked)
| ID | Task | Spec | Status |
|---|---|---|---|
| B-00 | Create the `build-code`, `test-cases` and `debug-code` skills, the module `CLAUDE.md` template and context-map checker | done |
| B-0 | Backend skeleton, roles, audit log, WhatsApp integration, notifications, offline sync API | 000 | blocked (G2) |
| B-1 | Subscriptions, skip/pause/redirect, customer app | 001 | blocked (G2, Q1, Q5, Q16, Q11) |
| B-2 | Cook availability and confirmation (WhatsApp) | 002 | blocked (G2, Q2, Q3, Q8) |
| B-3 | Fallback assignment engine | 003 | blocked (G2, Q1, Q3) |
| B-4 | Rider app: manifest, offline pickup/drop, proof, box tracking | 004 | blocked (G2, Q9, Q10, Q17, Q18) |
| B-5 | Incidents and compensation | 005 | blocked (G2, Q14, Q20) |
| B-6 | Ledger, payouts, reconciliation, admin web | 006 | blocked (G2, Q6, Q11) |
| B-7 | Ops mobile console and alerts | 007 | blocked (G2) |
| B-8 | Trials, referrals, ratings | 008 | blocked (G2, Q1, Q15, Q19) |

## Stage 6: Full testing
| ID | Task | Status |
|---|---|---|
| T-0 | Create the `initiate-app-testing` skill: system testing after all module tests pass, using module CLAUDE.md files and `test-cases` handoffs | done |
| T-1 | Per-module tests, started automatically by `test-cases` when a module's build completes; every acceptance criterion and invariant covered | todo |
| T-2 | End-to-end daily cycle simulation: confirm -> assign -> pickup -> drop -> box return | todo |
| T-3 | Cook-down and fallback scenarios, including no-candidate case | todo |
| T-4 | Rider offline test with no network, then reconnect, no duplicates | todo |
| T-5 | WhatsApp: templates, every language, undelivered messages, 24-hour window | todo |
| T-6 | Ledger and month-end reconciliation tests (the numbers must tally to the rupee) | todo |
| T-7 | Load test at launch scale (Q4: 15 or 50 cooks, 2,000 subscribers) | todo |
| T-8 | UAT with Ops and Finance on pilot data | todo |
| **G3** | **Test report accepted** | todo |

## Stage 7: Deploy
| ID | Task | Status |
|---|---|---|
| Dp-0 | Create the `deploy` skill: preflight, build once, staging, progressive rollout, canary meal, auto rollback, failure loop, hotfix lane, readiness tracker | done |
| Dp-1 | Environments, secrets, monitoring and alerting | todo |
| Dp-2 | WhatsApp number, business verification, templates approved per language (tracked in `docs/deploy/readiness.md`, started at design confirmation) | todo |
| Dp-3 | Pilot rollout with a few cooks and one office cluster | todo |
| Dp-4 | Rollback plan and on-call for the first weeks | todo |
| Dp-5 | Full launch | todo |

## Support skills (created)
| ID | Task | Status |
|---|---|---|
| X-1 | `resolve-bugs`: fetch tickets (Jira/ProofHub), triage, `debug-code`, `deploy` hotfix, report back | done |
| X-2 | `scope`: what fits in N days (default 15), `docs/scope/<N>-days.md`, started after requirements | done |
| X-3 | `open-questions`: client-owned and our-side gaps, `docs/open-questions.md` with a client-ready message | done |
