# admin design

Users and goals: Finance (Shatakshi) and deep ops, desktop browser. Goal: books tally to the rupee at month end.
Prototype: [prototype.html](prototype.html) (open in a browser; left menu jumps between screens, buttons toggle offline/error and empty states).

## Screen inventory
a1 reconciliation, a2 ledger, a3 payout run, a4 refunds and credits, a5 configuration

## ACs served
AC6.1-6.3 a2, AC6.4 a3, AC6.5-6.7 a1/a4, AC1.6 and AC5.4 a4

## Assumptions needing client answers
Q6 commission and price, Q11 gateway, wallet, refunds, Q5 and Q15 configuration values

## States to check
Gateway statement unavailable, difference not zero, empty ledger.

## Uncovered ACs
AC6.7 export is a button only
