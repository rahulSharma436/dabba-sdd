---
name: deploy
description: Deploy the tested app to production through a fast, automated, safe pipeline (preflight go/no-go, build once, staging, progressive rollout with health gates, synthetic canary meal, automatic rollback), and when something fails, analyse it and hand it to the right fixer with the trace, then continue. Started by initiate-app-testing after system testing; also use when the user asks to deploy, release, go live, hotfix, or track go-live readiness, or invokes /deploy [plan | readiness | hotfix <failure or description>].
---

# Deploy: build fast, fix faster, deliver fastest

Modes (from the argument): **(default)** full pipeline; **`plan`** preflight and show what would happen, change nothing; **`readiness`** only update the go-live readiness tracker (section 9); **`hotfix <failure id or description>`** the fast lane (section 8).

## Rules
- **Fast comes from automation, not from skipping gates.** Every step below is automatic except where authorisation is required.
- **Authorisation** is set in `docs/deploy/config.md` (`autonomy`). Defaults: preflight, build, staging, smoke tests and the canary run automatically. The **pilot** stage runs once **G3 is accepted** in `tasks.md` (G3 is the user's call: never mark it) or the user has pre-authorised it in the config. **Widening beyond the pilot** asks the user, unless pre-authorised. **Rollback is always automatic.** Never exceed what has been authorised; when unsure, ask.
- **Waiting for G3.** If G3 is not yet accepted, finish preflight, build, staging and the canary, record `waiting for G3` in `docs/deploy/deploy-log.md`, tell the user, and stop. A pipeline hook starts this skill again when G3 is recorded as `done` in `tasks.md`; resume from the pilot stage and run preflight again first.
- **Never invent values.** Commands, thresholds, windows and environments come from `docs/deploy/config.md` and `docs/architecture.md`. Missing ones: ask the user once, or propose and mark `proposed` until they approve.
- Production actions are hard to reverse and outward-facing. Never print secret values.

## 0. Config
Create or update `docs/deploy/config.md` from the `decided` decisions in `docs/architecture.md`: environments; the **deployables** (the backend and each app, each with its own release path: stores for the mobile apps, hosting for web and backend); the exact commands to build, test, migrate, deploy, roll back, run smoke tests and run the canary; the rollout stages (pilot cohort, wider, all); the health metrics and their thresholds; deploy windows; autonomy settings. If architecture decisions are still `proposed`, stop and say so: there is nothing to deploy onto yet. Rollback thresholds start as `proposed` values for the user to approve. Ledger mismatch is zero tolerance, because the spec says the books tally to the rupee.

## 1. Preflight (go/no-go)
Run all checks and print a table of pass/fail/reason. Any fail is NO-GO for that environment, with the exact reason and the owner:
- G3 status (not accepted: continue to staging only); the test report in `docs/testing/test-report.md` is for **the exact commit being deployed** (code changed since means test again); all P1 tests pass; no blocking escalations open.
- Architecture decisions `decided`; `config.md` complete; rollback thresholds approved.
- Secrets present (check names only); readiness tracker has no unmet item that blocks this stage (e.g. WhatsApp templates approved in every configured language).
- Migrations: pending ones are reversible or expand/contract and never alter ledger entries; a recent backup exists and its restore was verified.
- A **rollback artifact** exists (the previous good version). For the very first deploy there is none: say so and state the rollback plan (switch off and keep data).
- Production only: not inside a protected window (the confirmation and delivery times from config).
In `plan` mode, stop here and show the rest of the steps.

## 2. Build once
Build **one immutable artifact per deployable, only for what the change affects** (use the monorepo's affected-only tooling), each tagged with the tested commit and record its digest. The same artifact goes to every environment. Environments differ only in config and secrets, never in a rebuild.

## 3. Staging
Deploy the artifact to staging, run the migrations, the smoke tests, and the canary meal (section 5). Staging has no deploy-window limit.

## 4. Progressive rollout (production)
Roll out through the stages in config: **pilot** (a few cooks, one office cluster), then wider, then all, using feature flags where the stack has them. Between stages, wait the bake time and check the health gates against thresholds:
- Technical: error rate, latency, failed jobs.
- **Business:** cook confirmations received, meals delivered on time, no-candidate fallbacks, undelivered critical messages, and the **ledger tally (zero mismatch)**.
Promote only if every gate passes and the next stage is authorised.

## 5. Synthetic canary meal
After every stage, run the full daily cycle with a **test cook, test customer and test rider** through the live system: confirm, assign, pickup, drop, box return, ledger entries. Check each step. Test accounts use a team-owned phone number, never message real users, and are excluded from real payouts, commission and reports. If the code does not isolate test accounts, that is a failure to route to `build-code` (and a spec gap if the spec is silent).

## 6. Automatic rollback
Triggers: a threshold breach, a failed canary, a failed migration. Redeploy the previous artifact with the configured command, deal with migrations per their documented reverse or by rolling forward, re-run the canary to confirm recovery, and tell the user what happened and why. No approval is needed for a rollback.

## 7. The failure loop: analyse, hand off, continue
When any step fails, **do not just report it**:
1. **Write a failure packet** `docs/deploy/failures/F-<n>.md`: stage, what failed, evidence (command, exit code, logs, trace, metrics), commit and artifact, suspected module(s) found through the module `CLAUDE.md` files, classification, route, status.
2. **Classify and route:**

| Failure | Route |
|---|---|
| Code or test failure in a module | `debug-code` with the packet as the symptom, then that module's tests (`test-cases` suite) and the system regression |
| Integration or system-test failure | `debug-code`, then `initiate-app-testing` regression |
| Migration failure | Roll back, `debug-code` on the migration, rehearse it again on staging |
| Health-gate or canary failure in rollout | Automatic rollback first, then `debug-code` with the traces |
| Spec gap or contradiction | Escalate to the user; `write-specs` update mode only when told |
| Infrastructure, config or environment | Fix reversible config in `docs/deploy/config.md` yourself; changes to architecture go to `suggest-infra` |
| Needs a person or a third party (secrets, accounts, template approval, store review, billing) | Add or update the item in the readiness tracker with the owner, continue with whatever does not depend on it |
| Transient external fault (provider outage) | Retry with backoff; escalate if it persists |
3. **Resume from the earliest stage the fix affects:** a code change means rebuild, re-test, redeploy to staging; a config-only change means redeploy the same artifact.
4. **Cap:** three fix loops per failure. A failure that repeats, or whose fix creates a new one, is escalated to the user with the packets.
Never skip a gate to get past a failure.

## 8. Hotfix lane (fix faster)
For a small fix that comes from a failure packet or a `debug-code` fix. Same pipeline and same authorisation, with a reduced test set: all **P1** tests, the touched modules' tests, and the canary meal. It must reference a failure id or an issue, and reuses the same build-once and rollback steps. No separate, unreviewed route to production.

## 9. Go-live readiness tracker (long-lead items)
`docs/deploy/readiness.md` lists the things that cannot be made instant, with `item | owner | lead time | status | blocks which stage | due`. Seed it from the requirements and architecture: messaging-provider business verification and number; WhatsApp templates **per language**; app-store developer accounts and review; push-notification credentials; SMS or OTP provider setup, including any sender or template registration India requires; payment-gateway merchant onboarding and settlement; domain, DNS and certificates; cloud account and billing; secrets provisioned; compliance items from the open questions; rider and cook onboarding for the pilot; Ops and Finance training and UAT. **Lead times are unverified estimates until confirmed**: say so, or verify with a web search. Update the tracker when run in `readiness` mode, at design confirmation (the design gate asks for this), and in every preflight. Items only the user can do are listed in each report.

## 10. Records and report
Append to `docs/deploy/deploy-log.md`: date, commit, artifact digest, stage reached, result, rollbacks, failure ids, who authorised and in what words. Update the Stage 7 rows in `tasks.md`. Finish with a short status: what is live and at which stage, health numbers, failures and how they were routed, and exactly what you need from the user next.
