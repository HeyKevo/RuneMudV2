# T-136 — Scenario K: Seal creation, graph assembly, and influence

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-135, T-114B, T-110, T-111, T-112
- **Architecture contracts:** RM-ARC-018, RM-ARC-020, RM-ARC-024
- **Requirements:** PA-SEAL-001, PA-SEAL-005, PA-SEAL-006, PA-SEAL-007, PA-SEAL-008

## Goal
Prove transactional Seal creation and traversal of a deterministic graph of independent handcrafted Tile scenes.

## Scope
- Stage influence resource, preview, cancel once, then commit creation.
- Verify reservation, exactly-once consumption, rollback, and safe retry.
- Verify generation identity and deterministic recreation.
- Traverse multiple variable-size/shape Tiles through reciprocal cardinal transitions and return portal.
- Confirm Tiles are independent local scenes; no global non-overlap packing is required and abstract map layout is not gameplay geometry.
- Verify influence statistically or with controlled fixture.

## Acceptance criteria
- [ ] Preview precedes commit.
- [ ] Transaction reserve/cancel/consume/rollback/retry is correct.
- [ ] Committed inputs enter identity and same identity recreates graph/bindings.
- [ ] Changed input changes identity without universal different-result assertion.
- [ ] Several distinct Tile scenes connect reciprocally and are reachable.
- [ ] Variable local dimensions do not require global placement.
- [ ] Influence is observable.
- [ ] Entrance portal returns correctly.

## Verification
- Automated transaction/generation tests plus complete client traversal.

## Pass condition
The Seal is a coherent magical Tile graph with transactional, reproducible creation.
