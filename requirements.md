# Dabba: requirements (from discovery call 1 plus follow-up answers)

Tags: **[S]** stated in the call, **[I]** inferred (needs client confirmation), **[D]** decision/answer from the team after the call.

## Call log
| # | Date | Source | Speakers (role) | Speech-to-text corrections |
|---|---|---|---|---|
| 1 | 2026-12-16 (processed; call date not in file) | Dabba discovery call.docx | Aniruddha (founder, product owner), Rahul (ops lead, runs day to day with two more people), Mitul (delivery/riders), Shatakshi (finance), Vandith (our side, interviewer) | "home books" = home cooks; "launch" = lunch; "permission on every meal" = commission; "writers" = riders; "energies" = allergies; "jane" = Jain; "paws" = pause; "bare the cost" = bear; "re funds" = refunds; "near buy" = nearby. Transcript re-processed on 2026-12-16 with no new content; this pass adds the call log, the merge structure and a few gaps. |

## Problem
Home cooks have no reliable way to sell food. Office workers and students want ghar ka khana daily without thinking. Dabba is a monthly-subscription marketplace with its own delivery. Operations run on WhatsApp groups today. The pilot lost cooks and steel boxes, and the books were off.

## Surfaces (one backend and one API, role-based access) [D]
| Surface | Users | Form |
|---|---|---|
| Customer app | Subscribers | Public mobile app |
| Cook channel | Cooks | WhatsApp-first (Business API plus Flows), in the cook's WhatsApp language; simple web-link fallback for menu entry |
| Staff app | Riders and Ops | One internal mobile app, role-based screens. Riders: delivery. Ops: alerts-first, live board, one-tap actions |
| Admin web | Finance and deep ops | Browser dashboard (reconciliation, reports, configuration) |

## Decisions so far [D]
- Riders are Dabba employees and use **their own phones**. We can mandate the app, but we cannot manage the devices.
- Cooks prefer WhatsApp, in the **language WhatsApp runs in on their device**.
- Dabba handles WhatsApp Business API setup. **Budget is parked.**
- **Cook confirmation is a hard gate.** A cook is added to the available list only after confirming. No confirmation means no orders assigned.
- Ops wants a mobile app for speed. Finance stays on web.

## Functional requirements
**Customer**
- C1 [S] Find cooks nearby and subscribe monthly, paid in advance.
- C2 [S] Skip a day, pause for holidays, or redirect a meal to another address, before a cut-off.
- C3 [S] Dietary tags: allergies (e.g. peanut), Jain, no onion/garlic.
- C4 [S] Shared subscriptions (flatmates, families).
- C5 [S] Free trial for new customers; referral reward (value undecided).
- C6 [I] Order tracking, a way to report a late/wrong/missing meal, notifications (confirmation, cut-off reminders, cook substitution).

**Cook (WhatsApp)**
- K1 [S] Publish a weekly menu.
- K2 [S] Set daily capacity. The system must never assign more than that.
- K3 [S] Set own prices.
- K4 [S] Weekly payouts.
- K5 [D] Confirm availability (hard gate, see above).
- K6 [I] Report unavailability at short notice (sick, gas cylinder, festival).
- K7 [I] See tomorrow's order count. Receive reminders and escalations in their own language.

**Rider (staff app)**
- R1 [S] Multi-kitchen pickup, then drop-off before lunch.
- R2 [S] Offline-capable delivery marking.
- R3 [S] Steel box return tracking.
- R4 [S] Handle offices that don't allow riders past reception (see Q17).
- R7 [S] Rider app must show clearly whether a delivery was marked or not (pilot: app hung in a no-network basement and the rider could not tell). [I] a visible pending-sync state.
- R5 [I] Shifts/attendance, route batching, proof of delivery (photo/OTP), which is also evidence for disputes.
- R6 [D][I] Works on a wide range of personal Android phones. Needs rider consent for location tracking, and low battery/data use.

**Ops (staff app)**
- O1 [S] Proactive alerts before customers call.
- O2 [S] Automatic fallback cook assignment (manual today).
- O4 [S] Replace the WhatsApp-group operations of a three-person ops team with one live view and alerts (Rahul plus two more).
- O3 [I] Overrides: reassign, refund, flag an abuser. Live "today" board.

**Platform / finance**
- P1 [S] Commission on every meal.
- P2 [S] Trial-abuse prevention.
- P3 [S] Fault-based compensation (whoever caused the failure bears the cost).
- P4 [S] Ratings that favour good cooks, with a fair share of orders for new ones.
- P5 [S] Books tally to the rupee (advances, refunds, payouts).
- P6 [I] Immutable ledger and audit trail.
- P7 [S] Cut steel box losses (pilot: boxes lost). Linked to R3 and Q18.

## Non-functional
- Daily lunch SLA: a missed meal is a same-day failure.
- Offline-first rider app [S].
- Financial correctness [S].
- Scale: 15 cooks and 2,000 subscribers [S], with "fifty" unresolved (see open items).
- Multilingual cook messaging [D]. **WhatsApp templates need approved translations per language**, and (to verify) the API doesn't reliably tell us the device language, so we capture each cook's language at onboarding and store it.

## Things that don't add up
1. 2,000 subscribers / 15 cooks is about 133 meals per home kitchen. Rahul's "fifty" may be the cook count. Confirm.
2. "Never exceed capacity" vs "meal guaranteed daily". Fallback cooks need spare capacity that the system must plan for.
3. "Pay only for what you get" plus advance payment means a wallet/credit model, not plain monthly billing.
4. No cook-side cancellation policy was stated.
5. Pricing was never discussed.
6. Timeline and budget were cut off when Aniruddha dropped ("can we get it by..." has no end). Shatakshi ended the call, so delivery and rider topics beyond Mitul's first remarks, and pricing, were left for "next time".
8. **Cut-off strictness.** Rahul: timing matters because cooks buy ingredients early ("who pays for the sabzi"). Aniruddha: "we can't be very strict, people will leave", yet "customer pays only for what they get". Both cannot hold without Dabba absorbing the cost of late cancels. Flagged, not resolved (Q5, Q16).
9. **Fifteen vs fifty.** Rahul interrupted Aniruddha's "fifteen cooks" with "fifty"; Aniruddha replied "that's what I said". Not reconciled (see 1 and Q4).
7. **Is a subscription tied to one cook, or to a pool?** Customers "find a cook near them and subscribe", yet confirmation "adds the cook to the available list", which sounds like a pool. This decides the whole fallback design.

## Open questions
Numbers are stable Q numbers (Q1 = 1 etc.).
**Blocking**
1. Subscription tied to a specific cook, or assigned from the pool?
2. Confirmation cadence: daily for tomorrow, or weekly for the menu plus daily capacity? What is the confirmation deadline?
3. What happens to a cook's subscribers when she doesn't confirm?
4. Launch target: 15 or 50 cooks? Cities, localities, offices?
5. Cancellation cut-off time, and who bears the cost of late cancels?
6. Commission %, who sets meal price, any platform fee?
7. Launch date and any hard deadline.

**Important**
8. Languages cooks use (the list drives template translations).
9. How many riders at launch? Android only, or iOS too?
10. Rider consent and policy for location tracking on personal phones; any data/phone allowance?
11. Payment gateway, wallet, refund rules.
12. Access to pilot WhatsApp groups/spreadsheets and failure data.
13. Compliance (e.g. FSSAI for cooks).
14. What is "fair compensation" for a late/wrong/missing meal (meal credit, refund, amount, cap), and what evidence does a claim need?
15. Trial length and eligibility, referral reward value and payment condition, and the mechanism that gives new cooks a minimum share of orders.

16. [Important] Cut-off time and the cost of late cancels (Aniruddha vs Rahul, see item 8 above). Does Dabba pay the cook for ingredients already bought?
17. [Important] Offices that bar riders past reception: who receives the box, what counts as delivered, how is it proven?
18. [Important] Steel box loss: deposit, charge to customer, or liability? How many boxes in circulation and what loss rate in the pilot?
19. [Important] Trial-abuse key: what identifies a repeat trial user (phone, address, device, payment method)? One guy used the trial four times in the pilot.
20. [Important] Fault attribution when rider and kitchen blame each other (Mitul's example): what evidence decides (pickup scan time, photo, GPS)?

**Parked**: WhatsApp messaging budget.

**Answered**
| Q | Answer | Source |
|---|---|---|
| Rider devices | Dabba employees on their own phones | [D] follow-up |
| Cook language | Language WhatsApp runs in on the device (captured at onboarding) | [D] follow-up |
| Surfaces | Customer app, WhatsApp for cooks, staff app (riders plus ops), admin web | [D] follow-up |
| Cook confirmation | Hard gate | [D] follow-up |
| WhatsApp budget | Parked; Dabba sets up the Business API | [D] follow-up |

## Changelog
- **Call 1 (re-processed 2026-12-16)**: Added call log, Answered table and this changelog. Added R7, O4, P7 (stated in the call, previously only implied). Added "things that don't add up" 8 (cut-off strictness conflict) and 9 (fifteen vs fifty interruption). Added Q16-Q20. No requirement text changed or removed. No contradictions with earlier content. Specs possibly touched by the new items: specs/004-delivery.md (R7, Q17, Q18), specs/005-incidents.md (Q20), specs/001-subscriptions.md (Q16), specs/008-trials-ratings.md (Q19).
