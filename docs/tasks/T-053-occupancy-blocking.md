# T-053 — Occupancy and entity blocking

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-050, T-010
- **Requirements:** PA-COMBAT-018, PA-TILE-008

## Goal
Make combatants occupy physical space and block movement through their footprints.

## Scope
- Give each Entity a collision footprint used for movement legality in combat.
- Combine entity occupancy with the Tile's static collision in movement validation.
- Provide an extension point for abilities that permit moving through, over, or around a combatant.
- Provide an adjacency query built on real geometry, for later use by target selection.

## Out of scope
- Facing and flanking (T-054).
- Final formulas for positional bonuses.

## Acceptance criteria
- [ ] A combatant blocks another combatant's movement path.
- [ ] Static collision and entity occupancy are combined in one legality check.
- [ ] An adjacency query returns correct results from geometry.
- [ ] A pass-through exception can be expressed without special-casing individual abilities.

## Verification
- Tests: blocked path around a combatant, combined collision check, adjacency correctness, and a pass-through exception.

## Invariants to preserve
- Characters occupy space and block movement.
