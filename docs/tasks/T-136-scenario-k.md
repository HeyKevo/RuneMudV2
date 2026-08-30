# T-136 — Scenario K: Seal creation and influence

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-135, T-114B, T-110, T-111
- **Architecture contracts:** RM-ARC-018, RM-ARC-020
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

Verify the full creation transaction as part of the scenario:

1. Staging reserves the resources without consuming them.
2. Cancelling returns them and changes nothing.
3. Successful creation consumes them exactly once.
4. A forced generation failure rolls back completely: resources restored, no active Seal created.
5. Retrying neither double-consumes nor double-refunds.
6. The exact committed resource set is stored in the generation identity.
7. The same canonical identity recreates the same Map.
8. A changed input changes the identity. The test does **not** require a different Map unless the fixture is
   constructed to guarantee it.

Add automated tests for the transaction, generation reproducibility, and influence effect, and run the
traversal in the client.

## Acceptance criteria
- [ ] The predicted influence is shown before creation.
- [ ] The generated Map uses several handcrafted modules of varying size and shape.
- [ ] Staging reserves, cancelling releases, and successful creation consumes exactly once.
- [ ] A forced generation failure rolls back fully and creates no Seal; retry is safe.
- [ ] The committed resource set is stored in the generation identity.
- [ ] The Map is reproducible from its canonical identity.
- [ ] A changed input changes the identity, without any universal different-Map assertion.
- [ ] The influence is observable in the generated theme and content.
- [ ] The Entrance portal returns the Character to the Overworld.

## Verification
- Automated tests for reproducibility and influence, plus a client run of the full loop. Record the exact result of each.

## Pass condition
The Seal is a coherent magical realm, its Map is reproducible from its identity and inputs, and the influence is observable in the generated theme and content.
