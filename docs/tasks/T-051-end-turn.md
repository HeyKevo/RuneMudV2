# T-051 — End Turn and stall prevention

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-050
- **Requirements:** PA-COMBAT-017, PA-COMBAT-012, PA-EXEC-029

## Goal
Provide End Turn as a legal action for both the player and automation, and guarantee a turn can never stall forever.

## Scope
- Implement End Turn as a normal action available to any active combatant.
- Advance to the next combatant in the fixed order on end of turn.
- Require automation to end the turn when it can produce no further legal action.
- Detect a turn producing no progress and force resolution with a traced report rather than freezing.

## Out of scope
- Automation rule evaluation itself (T-089).

## Acceptance criteria
- [ ] End Turn is available manually and to automation.
- [ ] Ending a turn advances to the next combatant in the established order.
- [ ] Automation with no legal action ends the turn instead of stalling.
- [ ] A no-progress turn is detected, reported in the trace, and resolved.

## Verification
- Tests: manual and automated End Turn, order advance, no-legal-action auto-end, and no-progress detection.

## Invariants to preserve
- If automation cannot produce a further legal action, it must end the turn rather than stall indefinitely.
