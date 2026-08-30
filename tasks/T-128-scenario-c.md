# T-128 — Scenario C: full automated route

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-127, T-086, T-119, T-020A
- **Architecture contracts:** RM-ARC-002, RM-ARC-004, RM-ARC-021
- **Requirements:** PA-EXEC-003, PA-EXEC-009, PA-KNOW-004, PA-EXEC-022

## Goal
Prove full exploration automation across route, combat, Routine return, and gathering without persistent Rune memory.

## Scope
Execute:

1. Equip the full Mining Route Rune Set and start at route start.
2. Follow the cardinal route.
3. Atomically rescan each entered Tile.
4. In one Tile, publish a hostile and Iron in varying enumeration order and confirm priority remains stable.
5. Hostile Detected selects Engage; encounter starts; Standard Combat operates on Character turns.
6. After combat, Focus/current logical route state is freshly reevaluated; Iron triggers Mine Target.
7. Mine Target's normal Routine return routes correctly and route continues.
8. Exercise one soft failure and confirm same-cycle fallthrough.
9. Complete several route loops without manual input.

## Acceptance criteria
- [ ] Several loops complete unattended.
- [ ] Every Tile entry uses current atomic Known State.
- [ ] Detection order cannot change hostile-before-Iron priority.
- [ ] Combat begins through Engage, not by calling a combat Ability outside an encounter.
- [ ] Routine result/Return behavior does not resume a discarded interrupted call site.
- [ ] Mining and route continuation work after combat.
- [ ] Soft failure displays and lower behavior proceeds.
- [ ] No historical Tile memory drives decisions.

## Verification
- Deterministic automated integration test plus client run; record exact results.

## Pass condition
The loop proceeds through normal shared actions and fresh current-state evaluation without player input.
