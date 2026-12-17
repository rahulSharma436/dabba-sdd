# SPEC-002 Cook availability and confirmation (WhatsApp)

Status: Draft | Blocked by: Q2 (cadence and deadline), Q3 (unconfirmed cook), Q8 (languages)
Covers: K1, K2, K3, K5, K6, K7

## Summary
Cooks work entirely in WhatsApp, in their own language. Confirmation is a hard gate: a cook is on the available list only after she confirms. Default is not confirmed, and not confirmed means no orders assigned.

State per cook per delivery day: `NOT_CONFIRMED` (default) -> `CONFIRMED(capacity n)` or `DECLINED`.

## Acceptance criteria
- **AC2.1** Given a cook, when she posts or changes the weekly menu and her prices, then it is saved without Dabba approving her prices. Entry is by WhatsApp Flow, with a web-link fallback.
- **AC2.2** Given delivery day D, when time T1 on the previous day arrives, then the cook receives a template message in her language with tomorrow's menu and order count, and buttons *Confirm*, *Change capacity*, *Can't cook*.
- **AC2.3** Given she taps *Confirm*, then she becomes `CONFIRMED(n)` and joins the available list with capacity n.
- **AC2.4** Given she has not confirmed, then she is **never** assigned new orders, and she is not shown to customers as available. `[?]` Q3 what happens to her existing subscribers.
- **AC2.5** Given no reply, then a reminder goes out at T1+x and an Ops escalation at deadline T2.
- **AC2.6** Given capacity n, then assigned meals never exceed n. Lowering capacity below the assigned count triggers fallback for the overflow (SPEC-003).
- **AC2.7** Given a cook reports she cannot cook (sick, gas cylinder, festival) at any time, then fallback starts (SPEC-003) and Ops is notified.
- **AC2.8** Given a cook's language is missing or has no approved template, then no message is sent in a guessed language and Ops is alerted (AC0.3).
- **AC2.9** Every confirmation, decline and capacity change is logged with its message and timestamp (AC0.6).

## Out of scope
Weekly payout (SPEC-006). Ratings (SPEC-008).

## Open questions
Q2 daily vs weekly confirmation and the deadline T2. Q3 what happens to a non-confirming cook's subscribers. Q8 languages.

## Design needs
WhatsApp conversation scripts: daily prompt, capacity change, can't-cook, reminder, escalation, menu entry flow. One per supported language (wording to be translated by native speakers).
