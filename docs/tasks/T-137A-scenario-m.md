# T-137A — Scenario M: Reaction ownership

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-137, T-089A, T-061B
- **Architecture contracts:** RM-ARC-013, RM-ARC-019
- **Requirements:** PA-COMBAT-023, PA-COMBAT-025, PA-CTRL-007, PA-UI-017

## Goal
Prove the two Reaction ownership modes behave differently and correctly, and that neither stalls the
encounter.

## Scope
Execute and verify the scenario end to end:

1. Equip a Rune Set with Reaction ownership set to Manual, and unrelated Reflexes enabled.
2. Enter combat and cause a Reaction opportunity to be raised.
3. Confirm the player is prompted, that automation does not select a Reaction, and that accepting or
   declining does not stop the unrelated automation.
4. Confirm the pending prompt is not force-resolved by no-progress protection.
5. Switch the Rune Set to Automatic Reactions with an eligible Reaction Reflex, and repeat the opportunity.
6. Confirm the runtime selects deterministically in priority order and no manual prompt appears.
7. Remove the eligible Reflex and repeat once more.
8. Confirm the runtime declines cleanly and the encounter continues.

Add an automated integration test covering all three cases.

## Acceptance criteria
- [ ] Manual Reactions prompt the player and automation selects nothing.
- [ ] A manual Reaction leaves unrelated automation running.
- [ ] A pending manual Reaction decision survives an idle no-progress window.
- [ ] Automatic Reactions selects the same Reaction every run for the same state.
- [ ] No manual prompt appears under Automatic Reactions, and Stop Automation stays reachable.
- [ ] Automatic Reactions with no eligible Reflex declines cleanly, without stalling the encounter.

## Verification
- Automated integration test for all three cases plus a client run of each mode. Record the exact result of
  each.

## Pass condition
Manual Reactions prompt the player while unrelated automation remains active; Automatic Reactions choose
deterministically; Automatic mode with no eligible rule declines cleanly.
