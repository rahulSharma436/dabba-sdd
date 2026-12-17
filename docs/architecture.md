# Dabba: architecture proposals

All items are **proposals**. Only the team decides. All decisions except A-6 approved by the user on 2026-12-16. A-6 (WhatsApp provider) is skipped at the user's request and stays `proposed`. Costs are qualitative; no vendor prices or limits are stated here (all `unverified` until checked).

## Drivers
| Driver | Req IDs | Tag |
|---|---|---|
| Small scale: 15 cooks, 2,000 subscribers (maybe 50 cooks) | NFR, Q4 | [S] / unknown |
| Daily lunch SLA, hard cut-offs, morning confirmation, fallback assignment | C2, K5, O2, Q2, Q5 | [S]/[D] |
| Timed jobs: cut-off locks, confirmation reminders, escalation, weekly payouts | K4, K5, K7 | [S]/[I] |
| Cooks on WhatsApp, multilingual, approved templates | K1-K7, NFR | [D] |
| Rider app offline-first, own low/mid Android phones, no network in basements | R2, R6, R7 | [S]/[D] |
| Money correct to the rupee, immutable ledger, wallet-like advance model | P1, P3, P5, P6 | [S]/[I] |
| Live ops view and proactive alerts | O1, O4 | [S] |
| Proof of delivery (photo/OTP), box tracking | R3, R5, P7 | [S]/[I] |
| Location tracking with consent | R6 | [I] |
| Geo search for nearby cooks | C1 | [S] |
| Payment gateway, refunds | Q11 | unknown |
| Compliance (FSSAI, data protection) | Q13 | unknown |
| Budget, launch date, team size | Q6, Q7 | unknown |

## Decisions

### A-1 Architecture style
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: small scale, small team, financial correctness, one API for four surfaces [D].
Options: (a) modular monolith, one deployable API with internal modules (subscriptions, cooks, fallback, delivery, incidents, ledger, ops); (b) microservices; (c) serverless functions.
Trade-offs: (a) simple transactions across ledger and orders, easy to run; scales far past 2,000 subscribers. (b) operational weight with no stated need. (c) cold starts and awkward long timers/transactions.
**Recommendation: (a) modular monolith**, with module boundaries mirroring `specs/`, ledger as its own module.
Reversibility: moderate (modules can be split later). Changes if: scale far beyond Q4 answer.
Cost: low.

### A-2 Repo structure and monorepo tooling
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: four surfaces sharing one API contract; small team.
Options: (a) one monorepo with workspaces (apps: api, staff-app, customer-app, admin-web; packages: shared contracts/types); (b) one repo per surface.
**Recommendation: (a) monorepo** with a workspace tool (pnpm workspaces plus a task runner such as Turborepo), shared API contract package, module boundary lint rules, per-app deploy pipelines. Follow the build-code `templates/repo-layout.md`.
Reversibility: moderate. Changes if: separate vendor teams own surfaces.
Cost: low.

### A-3 Hosting, cloud and region
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: users in India (inferred from WhatsApp, ghar ka khana, IT park; city not stated, Q4), daily SLA, low ops capacity.
Options: (a) a major cloud, Mumbai-area region, managed services (containers plus managed Postgres); (b) a PaaS (simpler, less control); (c) self-managed VMs.
**Recommendation: (a) or (b) in an India region**, managed database, containerised API. Choose (b) if the team has no cloud ops skill.
Reversibility: hard-ish (data residency, managed DB). Changes if: client has a cloud commitment or compliance rule (Q13).
Cost: low to moderate.

### A-4 Database
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: money to the rupee, immutable ledger, relational data, scheduling queries, geo lookup.
Options: (a) PostgreSQL (transactions, constraints, PostGIS for nearby cooks); (b) a document store; (c) MySQL.
**Recommendation: (a) PostgreSQL**, double-entry ledger tables append-only with constraints, point-in-time recovery enabled.
Reversibility: hard. Changes if: nothing stated pushes otherwise.
Cost: low.

### A-5 Background jobs and scheduler
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: cut-off locks, confirmation deadlines, reminders and escalations, fallback assignment, weekly payouts, reconciliation.
Options: (a) Postgres-backed durable job queue (e.g. pg-boss style) with scheduled jobs; (b) Redis queue; (c) cloud scheduler plus functions.
Trade-offs: (a) one fewer system, jobs transactional with ledger writes. (b) faster, extra infra. (c) fragmented.
**Recommendation: (a)**, with idempotent jobs and a dead-letter view in the ops app. Missed jobs must alert ops.
Reversibility: easy. Changes if: job volume outgrows Postgres.
Cost: low.

### A-6 Messaging provider (WhatsApp)
Status: proposed
Key: yes
Drivers: cooks are WhatsApp-first [D], per-language approved templates, Flows for menu/capacity entry.
Options: (a) WhatsApp Business Cloud API directly; (b) a Business Solution Provider (BSP); (c) SMS/IVR fallback only.
Trade-offs: (a) direct, fewer middlemen, we build webhooks and retries. (b) faster onboarding and support, vendor markup. (c) does not meet the decision.
**Recommendation: decide between (a) and (b) after the budget unparks**; design the code behind a provider interface either way; store cook language at onboarding; verified idempotent webhook handler; web-link fallback for menu entry [D].
Reversibility: moderate if abstracted. Changes if: budget (parked), template approval delays.
Cost: unknown, ongoing per-message (unverified).

### A-7 Mobile approach and offline sync
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: customer app, staff app (riders plus ops), own Android phones [D], offline marking in basements [S].
Options: (a) one cross-platform framework (React Native or Flutter), local SQLite store with an outbox queue; (b) native per platform; (c) PWA.
Trade-offs: (a) one codebase for customer and staff apps. (b) double the effort. (c) weak offline, background and camera on low-end phones.
**Recommendation: (a)**, Android first for staff (Q9), offline outbox with idempotency keys, visible "pending sync" state (R7), light location pings only during shifts with consent (R6).
Reversibility: hard. Changes if: iOS needed for riders, or device tests show poor performance.
Cost: moderate.

### A-8 Web front end (admin)
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Options: a standard SPA/SSR web app on the shared API contract. Recommendation: simple web app, role-based, in the monorepo. Reversibility: easy.

### A-9 Authentication
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Options: phone number OTP for customers and riders/ops; cooks identified by WhatsApp number; email/SSO for admin finance. Recommendation: phone OTP via an SMS provider with role-based access on one API [D]. Reversibility: moderate. Cost: per-SMS (unverified).

### A-10 Push notifications
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Recommendation: FCM for Android (and APNs if iOS customers); WhatsApp or SMS as backup for critical ops alerts. Reversibility: easy.

### A-11 Object storage
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: delivery photos, menu images. Recommendation: cloud object storage with signed URLs and a retention rule; compress on device. Reversibility: easy.

### A-12 Maps, geo and routing
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: nearby cooks, multi-kitchen pickup order, drops before lunch. Options: PostGIS for search plus a maps/geocoding provider; routing is simple batching at this scale. Recommendation: PostGIS plus geocoding only; defer optimisation. Changes if: more than a few dozen routes per day.

### A-13 Payments
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Drivers: monthly advance, wallet-like credit, refunds, cook payouts. Options: an Indian payment gateway with UPI plus a payout product. Recommendation: choose after Q11; internal wallet balance recorded in the ledger, gateway as source of money in/out, daily gateway reconciliation. Reversibility: moderate.

### A-14 Observability
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Recommendation: structured logs, error tracking, job-failure and SLA metrics, uptime check, alert to ops channel; a synthetic daily check on the order pipeline. Cost: low.

### A-15 Environments, CI/CD and secrets
Status: decided
Key: yes
Approved: "approve all infrastructure decisions", 2026-12-16
Options: dev, staging, production; CI on every change (tests, lint, boundary checks); automated deploy to staging, gated promotion to production; secrets in the cloud secret manager; mobile builds through a store-distribution pipeline plus internal distribution for riders.
**Recommendation: as listed.** Reversibility: easy. Changes if: team size grows.

### A-16 Backups, security and compliance
Status: decided
Key: no
Approved: "approve all infrastructure decisions", 2026-12-16
Recommendation: managed daily backups plus point-in-time recovery, tested restore, encryption at rest and in transit, role-based access with audit log, minimal personal data (allergy data and location are sensitive), consent records for location. Compliance scope pending Q13 (FSSAI, Indian data protection law).

## Open infra questions
- IQ-1 City/region and launch localities (Q4) → region and maps choice. Client.
- IQ-2 Cook count 15 or 50 (Q4). Client.
- IQ-3 WhatsApp budget (parked) and BSP preference. Client.
- IQ-4 Payment gateway preference and wallet rules (Q11). Client.
- IQ-5 Riders count, Android only? (Q9). Client.
- IQ-6 Compliance requirements (Q13). Client.
- IQ-7 Launch date and budget (Q7, Q6). Client.
- IQ-8 Team skills (React Native vs Flutter, cloud). Us.
- IQ-9 Existing cloud commitments or vendors. Client.

## Deferred
- Microservices split (revisit at scale far past 2,000 subscribers).
- Redis, caching layer (revisit on measured load).
- Route optimisation (revisit past a few dozen routes per day).
- Multi-region, read replicas.
- Data warehouse and analytics.

## Risks
- WhatsApp template approval and per-language translations may delay cook onboarding.
- Offline sync conflicts for rider marking (mitigate with idempotent outbox).
- Fallback needs spare cook capacity, not a technical problem but affects the model.
- Money mismatches if the ledger is not append-only from day one.
- Unmanaged personal phones: no remote control over OS or battery settings.

## Changelog
- 2026-12-16, first run: file created from requirements.md (call 1 re-processed; new items R7, O4, P7, Q16-Q20). All decisions proposed; none decided.
- 2026-12-16, approval: user approved all 16 decisions (A-1 to A-16), recorded as `decided`.
- 2026-12-16, correction: user said "skip A6". A-6 reverted to `proposed` (approval removed); 15 of 16 decisions remain `decided`.
