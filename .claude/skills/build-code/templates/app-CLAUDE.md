# <app-name>

Root map: [../../CLAUDE.md](../../CLAUDE.md) (monorepo index) | Backend map: [../../backend/CLAUDE.md](../../backend/CLAUDE.md)

## Purpose and users
One line. The roles that use it and what each can do here. Specs and ACs implemented: `specs/...`. Designs: `designs/<surface>/`.

## Monorepo map
What this app touches, and nothing else.
| Needs | Where | How it is used |
|---|---|---|
| Backend capabilities | `backend/modules/<m>/CLAUDE.md` | through `packages/api-contracts` (endpoints used) |
| Shared packages | `packages/<p>/CLAUDE.md` | what it provides to this app |
| Requirements, specs, designs | `specs/...`, `designs/...` | the ACs and screens behind each feature |
**Sibling apps (never import):** which apps exist and what each is for.

## Boundaries
Allowed imports. Forbidden: other apps, backend module internals. How it is enforced (tool and rule).

## Layout
Feature folders or screens, and what each owns.

## Commands
Run, test, build and release **this app only**.

## Conventions
State management, offline storage and sync, i18n, error handling, config and secrets.

## Where to look
Task -> pointers, e.g. "change the skip flow: `features/...`, AC1.4, `specs/001-...`, `designs/customer/`".

## Change log
- YYYY-MM-DD: what changed and why (one line).
