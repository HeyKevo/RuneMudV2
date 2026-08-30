# T-017 — Discovered connectivity and known map state

- **Phase:** 1 — World and Tile model
- **Depends on:** T-016
- **Architecture contracts:** RM-ARC-015
- **Requirements:** PA-MAP-001, PA-MAP-002, PA-MAP-003, PA-VALID-003

## Goal
Track which Tiles and connections the Character has legitimately discovered, and expose only that view to the map and to navigation that requires known connectivity.

## Scope
- Split the former single notion of "discovered connection" into three distinct states (RM-ARC-015):
  - **visible/known exit** from the current Tile, whose destination may be unknown;
  - **destination known**, where the Tile on the far side has been identified;
  - **traversed connection**, which the Character has actually used.
- Record each state as the Character explores, and never infer a later state from an earlier one.
- Provide a known-connectivity graph query distinct from the full world graph, exposing all three states.
- Provide known-graph route finding for later route-return behavior, using only connections whose
  destination is known.
- Ensure undiscovered Tiles and unknown destinations are absent from this view entirely rather than merely
  hidden in UI. A visible exit stub may be exposed without exposing what lies beyond it.

## Out of scope
- Rendering the three states (T-042, T-044).
- Exit modelling itself (T-011).
- Perception of Entities and Nodes (T-020, T-020A, T-021).

## Acceptance criteria
- [ ] Entering a Tile marks it known and marks the used connection traversed.
- [ ] Seeing a North doorway records a visible exit while its destination remains unknown.
- [ ] Visible-exit, destination-known, and traversed states are independently queryable and never conflated.
- [ ] The known graph excludes undiscovered Tiles and unknown destinations.
- [ ] Route finding over the known graph fails when only an undiscovered route exists, and does not treat a
      visible exit with an unknown destination as a usable known connection.
- [ ] An unexplored future exit remains authorable as an uncertain assumption rather than an authoring-time error.

## Verification
- Tests: discovery on transition, independent state transitions across all three states, exposure of a
  visible exit without its destination, known-graph exclusion, known-route failure when only undiscovered
  paths exist, and no leakage of undiscovered data through the query API.

## Invariants to preserve
- The map and automation UI must not reveal hidden Tiles, concealed actors, or undiscovered information.
