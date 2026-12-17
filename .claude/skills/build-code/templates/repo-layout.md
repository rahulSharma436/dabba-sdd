# Monorepo layout (default proposal; the chosen one is recorded as a `decided` decision in docs/architecture.md)

```
/
├── CLAUDE.md                      slim root map: index of apps, backend, modules, packages (loaded every session)
├── requirements.md  flows.md  tasks.md      spec-driven artifacts stay at the root: one source of truth
├── specs/  designs/  docs/ (architecture.md, testing/, deploy/)  conversations/
├── apps/
│   ├── customer-app/   CLAUDE.md      app root map
│   ├── staff-app/      CLAUDE.md      role features as folders: features/rider, features/ops
│   └── admin-web/      CLAUDE.md
├── backend/
│   ├── CLAUDE.md                      service root map
│   └── modules/<capability>/          CLAUDE.md, src/, tests/ (one per spec capability)
├── packages/                          shared code, created when a second consumer needs it
│   ├── api-contracts/                 API types, schemas and event schemas: the only link between apps and backend
│   └── i18n/ design-tokens/ offline-sync/ whatsapp/ audit/
├── tests/system/                      cross-module tests (initiate-app-testing)
├── infra/                             infrastructure as code
└── .github/ (or the CI of record)     pipelines, CODEOWNERS
```
The cook has no app: that surface is `backend/modules/cook-availability` plus `packages/whatsapp`.

## Dependency rules (enforced by tooling, not just documented)
- `apps/*` depend only on `packages/*` (and call the backend through `api-contracts`). They never import backend module internals or another app.
- `backend/modules/*` depend on `packages/*` and on other modules' **public interface** only. They never import apps.
- `packages/*` are leaves: they import other packages (no cycles), never apps or modules.
- In `staff-app`, `features/rider` and `features/ops` do not import each other.
Enforce with the workspace tool's boundary rules or an import linter, and fail CI on a violation.

## Decisions to record in docs/architecture.md (suggest-infra proposes, the user decides)
- **Workspace and build tool** that fits the chosen stack. Criteria: affected-only build and test, caching, boundary enforcement, ability to run one app or module alone.
- **Contracts as code:** generate typed clients from `api-contracts` so three apps and the backend cannot drift. Backward-compatibility policy for the API (old rider apps stay in the field).
- **Per-deployable release:** deployables are the backend and each app. Each has its own pipeline and cadence (store review for mobile, hosting for web and backend). A change deploys only what it affects.
- **Ownership:** CODEOWNERS per app and module.
- **Versioning:** apps versioned independently, backend one version, contracts versioned with a compatibility rule.
- **Config and secrets** per deployable, never in the repo.

## Context tree (how Claude finds its way)
- Root `CLAUDE.md` stays short because it is loaded every session. It indexes everything.
- Each app's and the backend's root `CLAUDE.md` is that deployable's **map of the monorepo**: what it uses, what it must not touch, where to look. As I understand Claude Code's behaviour, nested `CLAUDE.md` files load when work happens inside that folder, so working in an app brings its map into context automatically.
- Each module's `CLAUDE.md` holds the detail: interface, invariants, debugging notes.
