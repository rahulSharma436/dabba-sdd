# Dabba: what we can deliver in 15 working days

Status: **proposed** (conditional on the capacity assumptions in [assumptions.md](assumptions.md), which are not yet confirmed)
Date: 2026-12-16. Basis: 15 working days. Confidence: **medium to low**. Sized against 64 draft acceptance criteria in 9 specs, but the specs are unreviewed and seven blocking questions are still open.

## Summary
At the end of 15 days a pilot group of cooks and subscribers can run one complete daily cycle: a cook confirms her capacity on WhatsApp, a customer subscribes and pays, skips or pauses before the cut-off, a rider marks pickup and drop on a phone that works offline, and Ops see a live board with alerts. Every rupee is recorded in the ledger. The full 15-cook, 2,000-subscriber launch, referrals and automated fault-based compensation are **not** in this scope.

## Deliverables
| ID | Outcome | Reqs / specs | Surfaces | Size | Days (best / likely / worst) | Depends on | Blocked by |
|---|---|---|---|---|---|---|---|
| D1 | Platform base: roles, login, audit log, WhatsApp hookup, cook language | 000 (AC0.1-0.8) | all | L | 5 / 7 / 10 | infra decisions | Q8 |
| D2 | Cook confirms tomorrow's capacity and sets menu and prices on WhatsApp; never assigned over capacity | K1-K3, K5; 002 (AC2.1-2.9) | WhatsApp | L | 4 / 6 / 8 | D1 | Q2, Q3 |
| D3 | Customer subscribes, pays in advance, dietary tags, skip, pause, redirect before cut-off | C1-C4; 001 (AC1.1-1.8) | Customer app | XL | 7 / 10 / 14 | D1 | Q1, Q5, Q11 |
| D4 | Rider sees manifest, marks pickup and drop offline, scans boxes, handles reception drop | R1-R4, R7; 004 (AC4.1-4.8) | Staff app | L | 5 / 7 / 10 | D1 | Q9, Q10, Q17, Q18 |
| D5 | Ops live board, alerts, one-tap overrides | O1, O3, O4; 007 (AC7.1-7.6) | Staff app | M | 3 / 5 / 7 | D2, D4 | none |
| D6 | Ledger: advances, commission, refunds, weekly payout figures, daily reconciliation | P1, P5, P6, K4; 006 (AC6.1-6.7) | Admin web | L | 5 / 7 / 9 | D1 | Q6, Q11 |
| D7 | Fallback: when a cook cannot cook, the system proposes and assigns another cook | O2, K6; 003 (AC3.1-3.6) | Ops, WhatsApp | L | 4 / 6 / 8 | D2, D3 | Q1, Q3 |
| D8 | Design, UX rounds, system testing, deploy to pilot | all | all | M | 4 / 5 / 7 | all | G1, G2, G3 |

Raw total likely is about 53 person-days. With the proposed team of four (about 60 person-days in 15 days, minus 20% buffer, about 48), not everything fits. Hence the cuts below.

## Milestones
- Days 1-3: infra decisions approved, platform base, designs started.
- Days 4-8: cook WhatsApp flow, customer subscribe and skip, rider offline marking.
- Days 9-12: ledger, Ops board, designs signed off.
- Days 13-15: simple fallback, system test, pilot deploy.

## Priority
- **Must:** D1, D2, D3 (subscribe, skip, pause), D4 (offline marking, boxes), D5 (board and alerts), D6 (advance, refund, commission, reconciliation).
- **Should:** D7 fallback as a **semi-automatic** version (system suggests the replacement, Ops confirm with one tap).
- **Could:** redirect meal to another address, shared subscriptions, order tracking.
- **Not in this scope:** see below.

## Not in this scope
| Item | Why | Next increment adds |
|---|---|---|
| Free trial, trial-abuse checks, referral rewards (C5, P2) | Value and rules undecided (Q15, Q19) | Trials and referral ledger |
| Ratings and new-cook share (P4) | Rule undecided (Q15) | Ranking and minimum share |
| Fault-based compensation (P3) | Rules undecided (Q14, Q20) | Claims, evidence, cost split |
| Fully automatic fallback | Depends on Q1 and Q3 | Auto-assignment with spare-capacity planning |
| iOS staff app | Q9 | iOS build |
| Scale beyond pilot, load tuning | Q4 (15 or 50 cooks) | Full launch hardening |

## At risk or needs client answers
| Q | What changes |
|---|---|
| Q1 | Subscription tied to a cook or the pool: changes D3 and D7 design completely |
| Q2, Q3 | Confirmation cadence and no-confirm handling: D2 and D7 |
| Q4 | 15 vs 50 cooks: capacity and fallback depth |
| Q5, Q16 | Cut-off and late cancel cost (AC1.5): D3 and D6 |
| Q6, Q11 | Commission, gateway and wallet rules: D3 and D6 |
| Q7 | Launch date. Whole plan unconfirmed without it |
| Q8 | Cook languages: template translations |
| Q9, Q10, Q17, Q18 | Rider scope: devices, tracking, reception handover (AC4.4), box liability (AC4.5) |
| Q19, Q20 | Trial-abuse signal and fault evidence: only affect items outside this scope |

## Lead-time items outside the build days
- WhatsApp Business verification and per-language template approval: can bound go-live; start in week 1. Duration unverified.
- Payment gateway merchant onboarding (KYC): start in week 1. Duration unverified.
- Android store review or internal distribution setup for the staff app.
- Client sign-off turnaround at G1, G2 and G3.

## Internal
- Assumptions: see [assumptions.md](assumptions.md); all unconfirmed, so this plan is conditional.
- Infrastructure: 15 of 16 decisions approved 2026-12-16; A-6 (WhatsApp provider) still proposed, so D1 and D2 build behind a provider interface.
- Risks: blocking questions unanswered by day 3 would push D3 and D7 out; the 15-vs-50 cooks answer could change sizing; sizes are still relative, not measured, and the specs are unreviewed (S-3).
- Changelog: 2026-12-16 first version, created after the re-processing of call 1.
- 2026-12-16 (update after write-specs): sized against 64 acceptance criteria; added AC references and Q19/Q20; noted A-6 status. No change to in/out of scope or day ranges. Assumptions still unconfirmed.
