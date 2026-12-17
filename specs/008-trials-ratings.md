# SPEC-008 Trials, referrals and ratings

Status: Draft | Blocked by: Q1 (pool vs tied), Q15 (trial, referral and new-cook rules), Q19 (trial-abuse signal)
Covers: C5, P2, P4

## Summary
New customers get a free trial, friends can earn a reward, and good cooks get more orders while new cooks still get a chance.

## Acceptance criteria
- **AC8.1** Given a phone number that has already had a trial, then it cannot start another. A second signal (payment instrument or delivery address) also blocks repeats, which covers the pilot case of one user taking four trials. `[?]` Q19 exact signals.
- **AC8.2** Given a referral, then a reward is created when the friend meets the condition. `[?]` Q15 reward value and condition.
- **AC8.3** Ratings come only from delivered orders and are shown for cooks.
- **AC8.4** Given pooled assignment, then the allocation favours well-rated cooks but guarantees new cooks a minimum share. `[?]` Q15 mechanism. Given tied subscriptions, then ranking affects cook discovery order instead. `[?]` Q1.
- **AC8.5** Trial and referral costs appear in the ledger (SPEC-006).

## Out of scope
Cook onboarding and approval policy.

## Open questions
Q1. Q15 trial length and eligibility, referral reward value and payment condition, new-cook minimum share, how ratings are weighted.

## Design needs
Trial and referral screens, cook rating display, cook discovery ordering.
