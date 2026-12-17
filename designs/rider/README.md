# rider design

Users and goals: Riders (Dabba employees on their own low/mid Android phones). Goal: pick up from several kitchens, drop before lunch, never wonder if an action was recorded.
Prototype: [prototype.html](prototype.html) (open in a browser; left menu jumps between screens, buttons toggle offline/error and empty states).

## Screen inventory
r1 shift and manifest, r2 pickup and box scan, r3 drop with proof, r4 saved not synced, r5 box returns, r6 reception handover, r7 sync status

## ACs served
AC4.1 r1/r2, AC4.2 r2/r3/r4/r7, AC4.3 r3, AC4.4 r6, AC4.5 r2/r5, AC4.6 r1, AC4.8 r4/r7. AC4.7 (low-end Android, low data) is a build-time constraint, not a screen.

## Assumptions needing client answers
Q9 riders count and OS, Q10 location consent and allowance, Q17 reception procedure, Q18 box deposit/liability

## States to check
Offline toggle, pending list, box count mismatch, cook not ready, reception-only office.

## Uncovered ACs
AC4.7
