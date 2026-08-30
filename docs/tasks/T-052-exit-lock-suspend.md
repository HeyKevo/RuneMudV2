# T-052 — Exit locking and noncombat action suspension

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-045, T-029, T-047A
- **Architecture contracts:** RM-ARC-006, RM-ARC-010, RM-ARC-017
- **Requirements:** PA-COMBAT-007, PA-COMBAT-008

## Goal
Prevent ordinary Tile exits from being used as combat movement, and cleanly suspend exploration behavior while combat is active.

## Scope
- Reject cardinal transition actions while combat is active, with a specific reason.
- Keep intra-Tile movement fully available during combat.
- Suspend or cancel gathering, route movement, and other exploration actions when combat begins, returning an appropriate result.
- Leave room for a future explicit flee action to override the exit rule without redesigning it.
- Leave the special-transition extension point from T-011 governed by the same rule, so a future non-cardinal
  transition is not accidentally exempt from combat exit locking.
- Suspend exploration actions through the shared action lifecycle from T-027A, not a bespoke mechanism.

## Out of scope
- Fleeing behavior, which is not required for pre-alpha.

## Acceptance criteria
- [ ] A cardinal transition during combat fails with a distinct reason.
- [ ] Intra-Tile movement remains legal during combat.
- [ ] A gather or route step in progress when combat starts resolves as suspended or cancelled with a reason.
- [ ] The exit rule is expressed so a future flee action can override it.

## Verification
- Tests: blocked transition reason, permitted intra-Tile movement, and suspension result on an in-progress exploration action.

## Invariants to preserve
- Normal Tile exits are not ordinary movement destinations while combat is active.
