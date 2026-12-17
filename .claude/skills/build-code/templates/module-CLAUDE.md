# <module-name>

**Purpose:** one line.
**Spec:** specs/00X-name.md | **Requirements:** IDs | **ACs:** AC.x.n, ... | **Tasks:** B-n.m, ...
**Status:** planned | in progress | done

## Responsibilities
- What this module owns.
**Not responsible for:** what looks like it belongs here but doesn't (and which module owns it).

## Public interface
The only things other modules may use (functions, API routes, events emitted/consumed). Link the file that defines them.

## Depends on
Allowed dependencies (modules, packages) and why. **Used by:** modules that call this one.

## Data owned
Tables/collections/files only this module writes.

## Invariants
Rules that must never break (e.g. "ledger entries are append-only"), each with the AC or spec it comes from.

## Assumptions and open questions
`[?] Qn` items this code depends on, and where the placeholder value lives (config key).

## Layout
- `src/...`: what each file or folder does (one line each).
- `tests/...`: how tests map to ACs (test names carry the AC id).

## Run and test
Exact commands.

## Debugging notes
Logs and ids to look at, likely failure points, how to reproduce, past root causes (latest first).

## Change log
- YYYY-MM-DD: what changed and why (one line).
