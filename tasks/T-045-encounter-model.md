# T-045 — Encounter model: combat as Tile state

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-013, T-018
- **Requirements:** PA-COMBAT-001, PA-COMBAT-002, PA-WORLD-002

## Goal
Model a combat encounter as a state of the current Tile, using that Tile's real geometry, rather than as a separate battlefield.

## Scope
- Define the encounter as state attached to the current Tile, holding participants, round and turn state, and encounter-scoped data.
- Reuse the Tile's existing bounds, collision, obstacles, hazards, and contents; load no alternate battlefield representation.
- Keep combat movement continuous and gridless within the Tile.
- Provide a clear in-combat versus out-of-combat query for the rest of the game.

## Out of scope
- Triggers and activation (T-046), initiative (T-047), resources (T-049).

## Acceptance criteria
- [ ] Starting combat does not change the Tile, its geometry, or its contents.
- [ ] Combat positions and distances use the same continuous space as exploration.
- [ ] The encounter is discoverable as state of the current Tile.

## Verification
- Tests: geometry identity across the combat boundary, gridless positioning, and encounter attachment to the Tile.

## Invariants to preserve
- Combat must not transition to a separate abstract battlefield.
