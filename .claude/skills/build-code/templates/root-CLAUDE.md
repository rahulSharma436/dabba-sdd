# <Project>: context map

Read this first. It is a map, so keep it short. Details live in each module's own `CLAUDE.md`.

## How to work here
- Spec-driven: `requirements.md` -> `specs/` -> `tasks.md` -> `designs/` -> code. Behaviour changes go to the spec first.
- Work on one task at a time. Load this file, the module's `CLAUDE.md`, its spec and the design for the surface. Do not read other modules' source: use their `CLAUDE.md` (public interface).
- Stack and architecture decisions: `docs/architecture.md`.

## Module map
| Module | Path | Purpose | Spec | Depends on | Status |
|---|---|---|---|---|---|

## App and service maps
Each deployable has its own root map, which is that deployable's view of the whole monorepo. Start there when working in it.
| Deployable | Map | What it is |
|---|---|---|
| apps/customer-app | apps/customer-app/CLAUDE.md | |
| apps/staff-app | apps/staff-app/CLAUDE.md | |
| apps/admin-web | apps/admin-web/CLAUDE.md | |
| backend | backend/CLAUDE.md | |

## Dependency rules
- Apps call the backend API only. Backend modules call each other through public interfaces or events, never internals.
- Dependencies point one way; no cycles. Allowed edges are listed in each module's "Depends on".

## Commands
- Run all tests: `<cmd>` | Context map check: `python3 -I .claude/skills/build-code/scripts/check_context_map.py .`

## Conventions
Naming, error handling, config for placeholder rules (times, percentages), money as integer minor units, idempotency for offline and webhook events.
