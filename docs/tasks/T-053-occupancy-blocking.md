# T-053 — Occupancy and entity blocking

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-050, T-010, T-018
- **Architecture contracts:** RM-ARC-016
- **Requirements:** PA-COMBAT-018, PA-TILE-008

## Goal
Own the combat-specific occupancy rules layered on top of the shared Entity footprint model. Entity blocking
itself is not a combat feature: the footprint foundation is owned by T-010 and T-018 and already applies
during exploration (RM-ARC-016).

## Scope
- Consume the shared footprint and combined blocking query established in T-010 and registered in T-018. Do
  not introduce a second occupancy model for combat.
- Define combat-specific movement legality on top of it, including any rules that apply only while an
  encounter is active.
- Provide an extension point for abilities that permit moving through, over, or around a combatant.
- Provide an adjacency query built on real geometry, for later use by target selection.

## Out of scope
- The Entity footprint foundation and exploration blocking (T-010, T-014, T-015, T-018).
- Facing and flanking (T-054).
- Final formulas for positional bonuses.

## Acceptance criteria
- [ ] A combatant blocks another combatant's movement path.
- [ ] Combat uses the same combined static-plus-dynamic blocking query as exploration, with no second model.
- [ ] The same Entity blocks movement identically inside and outside combat, absent an explicit exception.
- [ ] An adjacency query returns correct results from geometry.
- [ ] A pass-through exception can be expressed without special-casing individual abilities.

## Verification
- Tests: blocked path around a combatant, shared blocking query reuse, identical blocking behavior for the
  same Entity inside and outside combat, adjacency correctness, and a pass-through exception.

## Invariants to preserve
- Characters occupy space and block movement.
- Entity collision is never defined as a combat-only feature.
