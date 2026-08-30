# T-017 — Discovered connectivity and known map state

- **Phase:** 1 — World and Tile model
- **Depends on:** T-016
- **Requirements:** PA-MAP-001, PA-MAP-002, PA-MAP-003, PA-VALID-003

## Goal
Track which Tiles and connections the Character has legitimately discovered, and expose only that view to the map and to navigation that requires known connectivity.

## Scope
- Record discovered Tiles and discovered cardinal connections as the Character explores.
- Provide a known-connectivity graph query distinct from the full world graph.
- Provide known-graph route finding for later route-return behavior.
- Ensure undiscovered Tiles and connections are absent from this view entirely rather than merely hidden in UI.

## Out of scope
- The map screen (T-044).
- Perception of Entities and Nodes (T-020, T-021).

## Acceptance criteria
- [ ] Entering a Tile marks it and the traversed connection discovered.
- [ ] The known graph excludes undiscovered Tiles and connections.
- [ ] Route finding over the known graph fails when only an undiscovered route exists.
- [ ] An unexplored future exit remains authorable as an uncertain assumption rather than an authoring-time error.

## Verification
- Tests: discovery on transition, known-graph exclusion, known-route failure when only undiscovered paths exist, and no leakage of undiscovered data through the query API.

## Invariants to preserve
- The map and automation UI must not reveal hidden Tiles, concealed actors, or undiscovered information.
