# T-136 — Scenario K: Seal creation and influence

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-135, T-114, T-110, T-111
- **Requirements:** PA-SEAL-001, PA-SEAL-005, PA-SEAL-006, PA-SEAL-007, PA-SEAL-008

## Goal
Prove the Seal loop: stage a resource, see its influence, create and enter a coherent generated realm, and return.

## Scope
Execute and verify the scenario end to end:

1. Collect or receive the resource used for Seal influence.
2. Stage it in the Seal creator.
3. Observe the predicted influence.
4. Create and enter the Seal.
5. Traverse a generated Map containing several handcrafted variable-size Tiles.
6. Return through the Entrance portal.

Add an automated test for generation reproducibility and influence effect, and run the traversal in the client.

## Acceptance criteria
- [ ] The predicted influence is shown before creation.
- [ ] The generated Map uses several handcrafted modules of varying size and shape.
- [ ] The Map is reproducible from its identity and inputs.
- [ ] The influence is observable in the generated theme and content.
- [ ] The Entrance portal returns the Character to the Overworld.

## Verification
- Automated tests for reproducibility and influence, plus a client run of the full loop. Record the exact result of each.

## Pass condition
The Seal is a coherent magical realm, its Map is reproducible from its identity and inputs, and the influence is observable in the generated theme and content.
