# Cook (WhatsApp) design

Users: home cooks (e.g. Sunita), non-technical, WhatsApp in their own language. Goal: confirm tomorrow in one tap, set capacity, never be pushed past it.
No app and no prototype.html: the design is [conversations.md](conversations.md).

## Message inventory
C-1 daily prompt, C-2 confirmed, C-3 change capacity, C-4 reminder and escalation, C-5 can't cook, C-6 fallback offer, C-7 menu and prices (Flow), C-8 ready for pickup, C-9 payout notice, plus failure branches.

## ACs served
AC2.1 (C-7), AC2.2 (C-1), AC2.3 (C-2), AC2.4–2.5 (C-4), AC2.6 (C-3), AC2.7 (C-5), AC2.8 (failure branches), AC2.9 (logged), AC3.3–3.5 (C-6), AC4.1 (C-8), AC6.4 (C-9).

## Assumptions needing client answers
Q2 cadence and deadline, Q3 non-confirming cook's subscribers, Q8 languages, Q6 commission and payout day. Fallback pay rate = cook's own price (not stated).

## States to check
No reply, unsupported language, undelivered message, free-text reply, capacity below booked, no fallback candidate.
