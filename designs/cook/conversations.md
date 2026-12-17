# Cook channel: WhatsApp conversations (low fidelity)

Specs 002, 003, 006. Text is in English. **[T]** marks a string that needs translation by a native speaker; I have not machine-translated anything. Languages needed: open question **Q8**. Each cook's language is stored at onboarding (the API does not reliably tell us the device language).
Times T1 (daily prompt), T1+x (reminder), T2 (confirmation deadline), T4 (offer timeout) are **not decided** (Q2). Assumption shown wherever used.

## C-1 Daily prompt (template, sent at T1) — AC2.2
> **[T]** Namaste Sunita. Tomorrow (Tue 12 Jan) you have **18 meals** booked (2 Jain, 1 no onion/garlic, 1 peanut allergy).
> Menu: dal, rice, 3 roti, bhaji.
> Buttons: **[Confirm 18]** **[Change capacity]** **[Can't cook]**

*Assumption: Q2, confirmation is daily for the next day. If weekly, this message changes to a weekly menu plus daily capacity check.*

- Tap **Confirm 18** → C-2.
- Tap **Change capacity** → C-3.
- Tap **Can't cook** → C-5.
- No reply → C-4.

## C-2 Confirmed — AC2.3, AC2.9
> **[T]** Thank you. Tomorrow is confirmed: up to 18 meals. We will not send you more than this.

State becomes CONFIRMED(18), logged with timestamp.

## C-3 Change capacity — AC2.6
> **[T]** How many meals can you cook tomorrow? **[Flow: number picker 0–40]**
- Higher or equal to booked: → C-2 with the new number.
- Lower than booked (e.g. 14 of 18): > **[T]** Confirmed for 14. We will find other cooks for 4 meals. (fallback, spec 003)
- Failure: invalid number → "Please send a number" **[T]**.

## C-4 Reminder and escalation — AC2.5, AC2.4
> (at T1+x) **[T]** Sunita, we have not heard from you for tomorrow. Please confirm so we can send you orders. **[Confirm 18]** **[Can't cook]**
> (at T2, Ops alerted, cook sees nothing new)
- Still no reply: she is **not** assigned new orders and not shown as available (hard gate).
*Assumption: Q3, what happens to her existing subscribers is undecided. Ops see an alert with a manual reassign option.*

## C-5 Can't cook — AC2.7
> **[T]** We are sorry. Why? **[Sick]** **[Gas finished]** **[Festival / other]**
> **[T]** Okay, we will look after your customers. Please let us know when you are ready again.
Reason is logged, Ops notified, fallback begins (C-6 goes to other cooks).

## C-6 Fallback offer to another cook (spec 003) — AC3.3, AC3.4
> **[T]** Meena, can you cook **5 extra meals** tomorrow? Pay: Rs 85 each. (Dal, rice, roti, bhaji.) Reply by 19:00. **[Accept 5]** **[Accept 3]** **[No]**
- Accept → capacity raised, confirmation of total; reduces spare capacity.
- No or no reply by T4 → next candidate; no candidate → Ops alerted, customers refunded/credited (AC3.5).
*Assumption: pay rate for fallback meals equals the cook's own price; no stated rule.*

## C-7 Weekly menu and prices (WhatsApp Flow, web link fallback) — AC2.1
> **[T]** Send this week's menu. **[Flow: day → dish names → price]**
> Fallback link: "Use this link if the form does not open: …" **[T]**
No approval step for prices (they are the cook's business).

## C-8 Ready for pickup — AC4.1
> **[T]** Are the meals ready? **[Ready]** **[10 more minutes]**
Tap Ready updates the rider manifest.

## C-9 Payout notice — K4, AC6.4
> **[T]** This week: 112 meals. Earnings Rs … Commission Rs … Deduction Rs 180 (incident 21, late meal). Paid Rs … on Friday.
*Assumption: Q6 commission %, payout day not decided.*

## Failure branches (all) — AC0.3, AC2.8
- **No approved template in her language:** no guess; Ops alert "Cook has no template in Marathi".
- **Message not delivered** (phone off, number changed): Ops alert after the retry; the cook stays unconfirmed.
- **Reply outside the 24-hour window:** only templates can be sent (design uses templates for all outbound).
- **Cook sends free text** such as "kal nahi hoga": bot replies **[T]** "Please use the buttons" and Ops sees the text.

## Languages
Open question Q8 (list drives translations and template approvals).
