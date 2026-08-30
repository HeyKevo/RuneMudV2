# T-047 — Fixed initiative order and late involvement

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-046, T-005
- **Requirements:** PA-COMBAT-009, PA-COMBAT-010, PA-COMBAT-012

## Goal
Establish one fixed initiative order for every relevant Tile Entity at encounter start, and keep it stable for the whole encounter.

## Scope
- Assign initiative to every relevant Entity in the Tile when combat starts, including entities not yet participating.
- Never reroll initiative at the start of a round.
- Insert a later-joining Entity at its already-established position rather than at a new arbitrary place.
- Cycle turn order back to the first eligible combatant after the last acts.
- Use the seeded combat random stream so ordering is reproducible.

## Out of scope
- Hidden-participant display rules (T-048).
- The final initiative formula, which is deferred.

## Acceptance criteria
- [ ] Initiative is assigned once and does not reroll between rounds.
- [ ] An Entity drawn in later acts at its pre-established position.
- [ ] Turn order cycles correctly after the last combatant.
- [ ] The order is reproducible for a given seed.

## Verification
- Tests: no reroll across rounds, late joiner at its established slot, cycling, and seeded reproducibility.

## Invariants to preserve
- Initiative is fixed and exists independently of whether an entity is currently revealed or participating.
