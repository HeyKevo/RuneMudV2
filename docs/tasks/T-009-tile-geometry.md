# T-009 — Tile logical bounds and variable geometry

- **Phase:** 1 — World and Tile model
- **Depends on:** T-008
- **Requirements:** PA-TILE-001, PA-TILE-009, PA-SEAL-004, PA-VIS-006

## Goal
Give each Tile a logical playable area of any size and shape, so a corridor, a closet, and a boss arena are each exactly one Tile.

## Scope
- Model logical bounds as an arbitrary region rather than a rectangle-only field: rectangular, L-shaped, narrow corridor, and organic/irregular outlines.
- Provide containment and nearest-legal-point queries against the bounds for use by movement and navigation.
- Provide the data the bounds overlay (T-042) will need.

## Out of scope
- Obstacle collision inside the Tile (T-010).
- Rendering the bounds (T-042).

## Acceptance criteria
- [ ] A tiny Tile, a long corridor Tile, an irregular Tile, and a large arena Tile are each representable as a single Tile.
- [ ] Containment queries answer correctly for concave outlines.
- [ ] Size and shape use gameplay units with no dependency on sprite or tileset dimensions.

## Verification
- Tests: concave containment, nearest-legal-point at a concave boundary, and construction of all four representative shapes.

## Invariants to preserve
- Tile identity and connectivity never depend on visual pixel dimensions.
- Large physical size never splits a Tile into multiple gameplay rooms.
