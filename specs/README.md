# Dabba: spec-driven development (SDD)

Source of truth: [../requirements.md](../requirements.md) -> specs -> tasks -> designs -> code. Nothing is built that is not traceable to a spec, and every spec traces to a requirement ID.

## Stages and gates
| # | Stage | Output | Exit criteria |
|---|---|---|---|
| 1 | **Specs** | `specs/NNN-*.md` (behaviour as acceptance criteria) | Each spec reviewed. Blocking questions answered, or the assumption explicitly accepted |
| 2 | **Tasks** | [../tasks.md](../tasks.md) | Every acceptance criterion maps to at least one task |
| 3 | **Design** | `designs/` (via the `build-design` skill) | **GATE G1: designs confirmed by you** |
| 4 | **UX review / test** (starts automatically when a surface is confirmed: gate hook -> `ux-test` skill) | `designs/<surface>/ux-tests.md`, `designs/ux-findings.md`, `designs/ux-report.md`, `designs/real-user-test-kit.md` | Automatic rework loop (`ux-test` <-> `build-design`) finished; only escalations (spec gaps, open questions) left for you; no open S1. **GATE G2: revised designs signed off** |
| 5 | **Build** | Code, one task at a time | Each task meets its acceptance criteria |
| 6 | **Full testing** | Test report | Unit, integration, end-to-end daily cycle, offline, WhatsApp, ledger, load. **GATE G3** |
| 7 | **Deploy** | Staged rollout (pilot first) | Rollback plan, monitoring, WhatsApp templates approved |

Rules:
- **Gates are recorded in `tasks.md`.** Only the user passes G1, G2 and G3, in plain words. Recording G2 or G3 as `done` starts the next skill through the pipeline hook (G2 starts `build-code`, G3 resumes `deploy`). Approving every key infrastructure decision starts `write-specs`.
- A spec marked `Blocked` cannot enter Build. Its design may proceed only with the assumption shown on screen and in the findings.
- Never invent a business rule. If it was not said, it is an open question (numbered in requirements.md) and appears as `[?]` in the spec.
- Changes to behaviour go into the spec first, then tasks, then code.

## Specs
| Spec | Covers | Status | Blocked by |
|---|---|---|---|
| [000 Platform](000-platform.md) | Roles, auth, WhatsApp integration, i18n, audit, offline sync | Draft | Q8 |
| [001 Subscriptions and meal changes](001-subscriptions.md) | C1-C4, C6 | Draft | Q1, Q5, Q16, Q11 |
| [002 Cook availability and confirmation](002-cook-availability.md) | K1-K3, K5-K7 | Draft | Q2, Q3, Q8 |
| [003 Fallback assignment](003-fallback.md) | O2, K6 | Draft | Q1, Q3 |
| [004 Delivery and rider app](004-delivery.md) | R1-R7, P7 | Draft | Q9, Q10, Q17, Q18 |
| [005 Incidents and compensation](005-incidents.md) | C6, P3 | Draft | Q14, Q20 |
| [006 Ledger, payouts, finance](006-ledger.md) | P1, P5, P6, K4 | Draft | Q6, Q11 |
| [007 Ops console and alerts](007-ops.md) | O1, O3, O4 | Draft | none (thresholds TBD) |
| [008 Trials, referrals, ratings](008-trials-ratings.md) | C5, P2, P4 | Draft | Q1, Q15, Q19 |

Spec format: summary, acceptance criteria (Given/When/Then), out of scope, open questions, design needs.

Traceability: [traceability.md](traceability.md). Architecture: [../docs/architecture.md](../docs/architecture.md) (A-6 WhatsApp provider still proposed).
