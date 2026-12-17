# SPEC-001 Subscriptions and meal changes

Status: Draft | Blocked by: Q1 (cook-tied vs pool), Q5 and Q16 (cut-off and cost), Q11 (gateway and refunds)
Covers: C1, C2, C3, C4, C6 (partial)

## Summary
A customer subscribes monthly, pays in advance, and can skip, pause or redirect meals before a cut-off. They pay only for what they actually get.

## Acceptance criteria
- **AC1.1** Given a customer inside a cook's service area, when they subscribe and pay the advance, then the subscription is active from the chosen start date and the advance is recorded in the ledger (SPEC-006).
- **AC1.2** Given dietary tags (allergy such as peanut, Jain, no onion/garlic), when the subscription is created, then tags are stored on it, and a cook is shown or assigned only if she can honour them.
- **AC1.3** Given a shared subscription (flatmates, family), when it is created, then one subscription can cover more than one meal per day. `[?]` Payer vs members and separate addresses are undecided.
- **AC1.4** Given a skip, a pause range or a redirect request made **before cut-off T3**, then it is accepted, the cook's order count and the rider manifest update, and the customer is credited or refunded per policy.
- **AC1.5** Given the same request made **after T3**, then the outcome follows the late-change rule. `[?]` Q5, Q16 (Aniruddha wants flexibility, Rahul wants a firm cut-off because cooks buy early).
- **AC1.6** Given a meal that is skipped in time or not delivered through Dabba's fault, then the customer is not charged for it ("only pays for what they get").
- **AC1.7** Given a free trial customer, then the trial rules of SPEC-008 apply before any payment is taken.
- **AC1.8** The customer sees the next delivery's status and gets confirmation messages for every change they make.

## Out of scope
Payment gateway integration details (SPEC-006). Ratings (SPEC-008).

## Open questions
Q1 tied to one cook, or assigned from the pool. Q5 cut-off T3 and who pays for ingredients on late cancels. Q11 wallet vs direct payment, refund rules.

## Design needs
Cook discovery, subscription flow, dietary preferences, skip/pause/redirect calendar, shared subscription setup, order status, "report a problem" entry.
