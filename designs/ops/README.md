# ops design

Users and goals: Ops (Rahul and two others). Goal: know about a problem before the customer calls, act in one or two taps.
Prototype: [prototype.html](prototype.html) (open in a browser; left menu jumps between screens, buttons toggle offline/error and empty states).

## Screen inventory
o1 alerts inbox, o2 live board, o3 alert detail and actions, o4 call and log, o5 reassign, o6 acknowledge, o7 incident

## ACs served
AC7.1 o1/o2, AC7.2 o1, AC7.3 o3/o5/o7, AC7.4 o3-o7, AC7.5 o1/o3/o6, AC7.6 o3, AC5.2-5.3, AC5.7 o7

## Assumptions needing client answers
Alert thresholds T2/T5/T6, unsynced limit, Q3, Q14, Q20

## States to check
Connection lost, nothing to show, already acknowledged, not enough spare capacity in fallback.

## Uncovered ACs
AC5.2 detailed timeline (only summarised in o7)
