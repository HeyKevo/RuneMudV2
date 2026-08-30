# T-130 — Scenario E: Movement Stop

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-129, T-087
- **Requirements:** PA-EXEC-021, PA-EXEC-026, PA-UI-006

## Goal
Prove Movement Stop behaves as the one hard automation failure, with a clear reason and a still-playable Character.

## Scope
Execute and verify the scenario end to end:

1. Create or equip a route containing a required direction that is absent at runtime.
2. Start automation.
3. The Movement action fails.

Verify the game reports the missing exit, enters Movement Stop, stops automation, and leaves the Character manually playable. Add an automated integration test, and also cover the unreachable-route-start variant.

## Acceptance criteria
- [ ] The missing exit is reported with a specific player-visible reason.
- [ ] The entire Automation Runtime stops.
- [ ] The Character remains fully playable manually afterward.
- [ ] The unreachable-route-start variant produces the same hard failure.
- [ ] The event appears in the trace.

## Verification
- Automated integration test for both variants plus a client run. Record the exact result of each.

## Pass condition
The game reports the missing exit, enters Movement Stop, stops automation, and leaves the Character playable manually.
