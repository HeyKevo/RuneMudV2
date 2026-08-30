# T-042 — Exit readability and Tile bounds overlay

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-041, T-011, T-009, T-017
- **Requirements:** PA-TILE-009, PA-TILE-010, PA-UI-004, PA-MAP-003

## Goal
Make the current Tile's known exits readable during normal play, and provide an optional overlay showing logical bounds and exits without degrading the artwork.

## Scope
- Show known cardinal exits through HUD indicators, environment composition, or both.
- Implement a toggleable overlay drawing the Tile's logical bounds and exit positions.
- Ensure the overlay is optional and never permanently covers the artwork.
- Source exits from known state so undiscovered or concealed connections never appear.

## Out of scope
- The map screen (T-044).
- Known-entity overlays (T-104).

## Acceptance criteria
- [ ] Available cardinal exits are readable in normal play.
- [ ] The bounds overlay toggles on and off and matches the Tile's logical bounds, including irregular shapes.
- [ ] No undiscovered exit is displayed.

## Verification
- Run the client on a rectangular and an irregular Tile; toggle the overlay and compare against the logical bounds; confirm an undiscovered exit is not shown.

## Invariants to preserve
- Discovery-safe information only.
