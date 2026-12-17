# SPEC-000 Platform (cross-cutting)

Status: Draft | Blocked by: Q8 (cook languages)
Covers: foundations for every other spec.
Architecture: approved decisions A-1 to A-5 and A-7 to A-16 in `docs/architecture.md` (modular monolith in a monorepo, PostgreSQL, Postgres-backed jobs, cross-platform mobile with offline outbox). A-6 (WhatsApp provider) is still `proposed`: build behind a provider interface.

## Summary
One backend and one API with role-based access serving four surfaces: customer app, cook WhatsApp channel, staff app (riders and ops), admin web.

## Acceptance criteria
- **AC0.1** Given any request, when it reaches the API, then the caller's role (customer, cook, rider, ops, finance, admin) decides what it can read and do; a user never sees another role's screens or data.
- **AC0.2** Customers sign in with phone OTP. Cooks are identified by their verified WhatsApp number, set up by Ops. Riders, ops and finance use invited staff accounts. `[I]`
- **AC0.3** Given a cook, when the system messages her, then it uses her stored language with an approved WhatsApp template. If no approved translation exists, the message is not sent in a guessed language; Ops is alerted instead.
- **AC0.4** Every inbound and outbound WhatsApp message and its delivery/read status is stored and linked to the cook and the delivery day.
- **AC0.5** Given an undelivered critical message (e.g. the confirmation prompt), when it fails or stays unread past a threshold, then Ops is alerted to call the cook.
- **AC0.6** Every state change (cook confirmation, order change, refund, override) is logged with who, when and via which channel. The log cannot be edited.
- **AC0.7** The staff app accepts offline events (pickup, drop, box scan) as idempotent uploads carrying device timestamps, so retries never double-count.
- **AC0.8** Push notifications reach the customer app and the staff app.

## Out of scope
Payments (SPEC-006). WhatsApp messaging budget (parked).

## Open questions
Q8 languages cooks use (drives template translations). Customer-app languages. `[?]`

## Design needs
Onboarding screens for customer and staff, role switcher if one person holds two roles, language indicator in Ops view of a cook.
