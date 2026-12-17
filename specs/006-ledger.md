# SPEC-006 Ledger, payouts and finance

Status: Draft | Blocked by: Q6 (commission and price), Q11 (gateway, wallet, refunds)
Covers: P1, P5, P6, K4

## Summary
Every rupee is an append-only ledger entry, so the books tally exactly at month end. Cooks are paid weekly.

## Acceptance criteria
- **AC6.1** Ledger entries are append-only. A mistake is corrected with a new entry; no entry is edited or deleted.
- **AC6.2** Entry types include: advance received, meal earned, skip credit, refund, commission, cook payout, penalty recovery, trial and referral cost.
- **AC6.3** Every entry links to its cause (subscription, order, incident, payout run).
- **AC6.4** Weekly cook payout = delivered meals x the cook's price - commission - recoveries. `[?]` Q6 commission %.
- **AC6.5** Given month end, then a report ties together advances held, revenue earned, payouts and refunds, and reconciles against the payment gateway statement with differences listed.
- **AC6.6** Given a refund or credit, then the customer's balance and the ledger match at all times.
- **AC6.7** Finance can export the ledger and the reconciliation to a spreadsheet.

## Out of scope
Taxes and invoicing rules (to be confirmed). Gateway integration choice (Q11).

## Open questions
Q6 commission %, who sets meal price, any platform fee. Q11 wallet vs direct payment, refund rules, gateway.

## Design needs
Admin web: ledger view, payout run and approval, month-end reconciliation, refunds. Cook-side payout notice on WhatsApp.
