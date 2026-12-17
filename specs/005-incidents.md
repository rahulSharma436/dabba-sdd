# SPEC-005 Incidents and compensation

Status: Draft | Blocked by: Q14 (compensation rule), Q20 (evidence that decides fault)
Covers: C6, P3

## Summary
When food is late, wrong or missing, the customer is compensated fairly, and the party at fault bears the cost. The customer never waits for Dabba to settle who is at fault.

## Acceptance criteria
- **AC5.1** Given a delivered or missed meal, when the customer reports a problem (late / wrong / missing, optional photo), then an incident is opened and Ops is notified.
- **AC5.2** Given an incident, then the system compares cook ready time, rider pickup, drop time and proof, and proposes a fault owner: cook, rider (Dabba), or customer. `[?]` Q20 which evidence wins when rider and kitchen blame each other.
- **AC5.3** Ops can override the proposed owner with a written reason. The override is logged.
- **AC5.4** Given the incident is accepted, then **Dabba pays the customer first**, per the compensation rule `[?]` Q14.
- **AC5.5** Given the cook was at fault, then the cost is recovered from her next payout. Given the rider was at fault, then it is Dabba's own cost (riders are employees).
- **AC5.6** Every step creates ledger entries (SPEC-006) and an audit record.
- **AC5.7** Given customer abuse (repeated claims), then Ops can flag the account (SPEC-008).

## Out of scope
Rider performance management. Legal disputes.

## Open questions
Q14 what "fair compensation" is (meal credit, refund, amount, cap), and the evidence required for a claim.

## Design needs
Report-a-problem flow, incident detail with timeline, fault proposal and override, cook-side notice of a deduction.
