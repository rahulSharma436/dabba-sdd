# SPEC-004 Delivery and rider app

Status: Draft | Blocked by: Q9 (rider count, OS), Q10 (location consent), Q17 (reception handover), Q18 (box deposit/liability)
Covers: R1-R7, P7

## Summary
Dabba's own riders (on their own phones) pick up from several kitchens and drop before lunch. The app must work with no network, track steel boxes, and give a clear status for every action.

## Acceptance criteria
- **AC4.1** Given the day's orders, then each rider gets a manifest grouped by kitchen with ready times. A cook's *Ready* tap on WhatsApp updates it.
- **AC4.2** Given a pickup or drop with no network, then the action is saved on the phone, shown as *saved, not yet synced*, and uploaded when the network returns (AC0.7). The rider never has to guess whether it was recorded.
- **AC4.3** Given a drop, then the rider records proof (OTP or photo). The proof and timestamp are kept for disputes (SPEC-005).
- **AC4.4** Given an office that does not let riders past reception, then the rider can record a handover to a named contact or reception, with proof. `[?]` Q17 The agreed procedure per office.
- **AC4.5** Given a steel box, then it is scanned out (kitchen -> rider -> customer) and back in. Unreturned boxes are tracked per customer and per cook. Box losses are reported per cook, customer and rider so they can be reduced (P7). `[?]` Q18 deposit, fee or liability.
- **AC4.6** Given shifts, then attendance is recorded. Location is collected only during a shift and only with the rider's recorded consent. `[?]` Q10.
- **AC4.7** The app runs on a wide range of low-end Android phones with low battery and data use. `[?]` Q9 whether iOS is needed.
- **AC4.8** Given a rider who has unsynced actions for longer than a threshold, then Ops is alerted (SPEC-007).

## Out of scope
Route optimisation beyond simple batching (later). Compensation (SPEC-005).

## Open questions
Q9 number of riders and OS. Q10 consent and any data/phone allowance. Q18 box deposit, fee or liability and pilot loss rate. Q17 office handover procedures.

## Design needs
Manifest, pickup and drop screens, offline status states, box scan, shift start/end, reception handover.
