# SPEC-003 Fallback cook assignment

Status: Draft | Blocked by: Q1, Q3
Covers: O2, K6, the "guaranteed lunch every working day" promise

## Summary
When a cook cannot cook, the system finds another confirmed cook automatically so the customer still gets lunch. Today this is done by calling cooks by hand.

## Acceptance criteria
- **AC3.1** Fallback starts when a cook declines, has not confirmed by T2, reports a problem on the day, or lowers capacity below the assigned count.
- **AC3.2** Candidates are cooks who are confirmed, have spare capacity, are within delivery range, and can honour the affected customers' dietary tags (allergy, Jain, no onion/garlic).
- **AC3.3** Given a candidate, then she receives a WhatsApp offer (*Accept N meals*). Acceptance reduces her spare capacity; each affected customer is told about the substitution.
- **AC3.4** Given no acceptance by T4, then the system tries the next candidate, and escalates to Ops when none remain.
- **AC3.5** Given no cook is found, then the customer is credited or refunded for that day and the failure is logged as a Dabba-side miss.
- **AC3.6** Given the assignment ceiling (a percentage of confirmed capacity, `[?]` to be agreed with the client), then normal assignment never fills a cook completely, so fallback capacity exists.

## Out of scope
Compensation amounts (SPEC-005). Ratings.

## Open questions
Q1 if subscriptions are tied to a specific cook, a substitution is temporary per day; if pooled, it is a normal reassignment. Q3 behaviour for a non-confirming cook's existing subscribers. Value of the assignment ceiling.

## Design needs
Cook-side offer message; customer-side substitution notice; Ops view of in-progress fallbacks and unresolved ones.
