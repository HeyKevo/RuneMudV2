# T-051 — End Turn and stall prevention

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-050, T-047A
- **Architecture contracts:** RM-ARC-010, RM-ARC-019
- **Requirements:** PA-COMBAT-017, PA-COMBAT-012, PA-EXEC-029

## Goal
Provide End Turn as a legal action for both the player and automation, and guarantee a turn can never stall forever.

## Scope
- Implement End Turn as a normal action available to any active combatant.
- Advance to the next combatant in the fixed order on end of turn.
- Require an automated or non-player turn to end when its controller can produce no further useful legal
  action.
- Watchdog an automated or non-player controller that stops responding: trace the event and safely end that
  controller's ownership of the turn rather than freezing the encounter.
- Never force-end a manually controlled human turn for inactivity. A manual turn ends only through End Turn
  or another explicit game rule, and pre-alpha defines no manual-turn timeout (RM-ARC-019).

## Out of scope
- Automation rule evaluation itself (T-089).

## Acceptance criteria
- [ ] End Turn is available manually and to automation.
- [ ] Ending a turn advances to the next combatant in the established order.
- [ ] An automated or non-player controller with no useful legal action ends its turn instead of stalling.
- [ ] An unresponsive automated or non-player controller is traced and its turn ownership safely ended.
- [ ] A manually controlled human turn is never force-ended for inactivity, however long the player waits.
- [ ] A pending manual Reaction decision is likewise never force-resolved by no-progress protection.

## Verification
- Tests: manual and automated End Turn, order advance, no-legal-action auto-end for automated and non-player
  controllers, unresponsive-controller watchdog, and an idle human turn surviving well past any watchdog
  threshold.

## Invariants to preserve
- If automation cannot produce a further legal action, it must end the turn rather than stall indefinitely.
- No-progress protection must never end a manually controlled human turn.
