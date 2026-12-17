# Dabba: step 2, user journeys and system flows (draft)

T1, T2... are placeholders for times the client has not given us. Nothing here is a final rule. Items marked **?** depend on an open question in requirements.md.

## Flow 1: Daily cook confirmation (the gate)
Cook state per delivery day: `NOT_CONFIRMED` (default) -> `CONFIRMED(capacity n)` | `DECLINED`.

1. **Prompt (WhatsApp, cook's language, template message).** Sent at T1 the day before. Shows tomorrow's menu and the current order count. Buttons: *Confirm*, *Change capacity*, *Can't cook*.
2. **Confirm** -> the cook is added to the available list with capacity n. n can never be exceeded by new assignments.
3. **No reply** -> reminder at T1+x, then an escalation to Ops at the confirmation deadline T2. The cook stays `NOT_CONFIRMED` and is **not assignable**.
4. **Can't cook / no confirmation at T2** -> Flow 3 (fallback) for every subscriber already attached to her **?**
5. Every state change is logged (who, when, via which message) so disputes can be answered later.

Design notes:
- Template messages are needed because the free-form reply window is 24 hours, and each template needs approved translations in every cook language.
- Capacity is a hard cap. A change to a **lower** capacity after confirmation also triggers fallback for the overflow.

## Flow 2: Customer skip, pause, redirect
1. Customer picks a date and the action (skip / pause range / redirect address).
2. System checks the **cut-off T3** (open question).
3. **Before T3**: the change is accepted, the cook's order count drops, and the customer's meal credit is kept or refunded per policy **?**
4. **After T3**: the change is rejected, or accepted as "no refund; meal may be donated or given to the rider" **?** The cook's ingredient cost is the point of contention.
5. Cook is notified of the new count (WhatsApp). Redirects also notify the rider.

## Flow 3: Cook can't cook (fallback)
1. Trigger: cook declines, doesn't confirm by T2, or reports a problem on the day (sick, gas, festival).
2. System lists **candidate cooks**: confirmed, with spare capacity, within delivery range, matching dietary tags (allergy, Jain, no onion/garlic) and the customer's plan.
3. System offers the meals to a candidate via WhatsApp (*Accept N meals*). Acceptance reduces her spare capacity.
4. If nobody accepts by T4, escalate to Ops with the affected customers listed, and tell customers about the substitution.
5. If no cook is found, refund or credit the customer for that day **?** and log it as a Dabba-fault failure.

Key point: fallback only works if enough cooks carry **spare capacity**. We need a rule such as "keep at most 85-90% of confirmed capacity assigned" (the figure is a guess, to be set with the client).

## Flow 4: Delivery day
1. **Pickup batches:** the system groups pickups by kitchen and rider and sets a ready time. The cook marks *Ready* (WhatsApp button).
2. **Rider** picks up across several kitchens and marks each pickup (works offline, syncs later, with a timestamp from the device).
3. **Drop:** the rider marks delivery with proof (OTP or photo). Reception-only offices use a handover contact and a "left with reception" proof **?**
4. **Offline:** actions are stored on the phone, shown as *saved, not yet synced*, and uploaded when the network returns. The rider always sees a clear status, which fixes the "did it get marked?" complaint.
5. **Box return:** each steel box is scanned out (kitchen -> rider -> customer) and back in. Unreturned boxes are tracked per customer and per cook (deposit or fee policy **?**).
6. **Ops board:** shows each order's state. It alerts on "not picked up by T5", "no drop by T6" and "cook not ready".

## Flow 5: Late, wrong or missing meal (compensation)
1. Customer reports through the app (reason plus optional photo) or Ops logs it.
2. System compares **timestamps and proof** (cook ready time, rider pickup, drop) and **proposes a fault owner**: cook, rider (Dabba), or customer.
3. Ops can override with a reason.
4. Customer compensation is **always paid immediately by Dabba**, then **recovered from the cook's payout** if the cook was at fault. Rider fault is Dabba's own cost, because riders are employees. This ends the rider-vs-kitchen argument for the customer.
5. Ledger entries are created for the refund and the cost recovery.

## Flow 6: Money and month-end
Every money event is an **append-only ledger entry**: advance received, meal delivered (earned), skip credit, refund, commission, cook payout, penalty recovery, trial/referral cost.
- Weekly cook payout = delivered meals x cook price - commission - recoveries.
- Month-end report ties together advances held, revenue earned, payouts and refunds, so Shatakshi's books can be reconciled automatically against the gateway statement.
- No manual edits: corrections are new entries.

## Free trial and referral (abuse control)
- One trial per verified phone number, plus a second signal such as payment instrument or delivery address, to catch the "four trials" case.
- The referral reward value and when it is paid (on the friend's first paid month?) are undecided.

## What I'd confirm before designing further
Subscription tied to one cook or to the pool, the confirmation deadline, the cancel cut-off and who bears the cost, and the box deposit policy. Flows 1 and 3 change substantially depending on the first answer.
