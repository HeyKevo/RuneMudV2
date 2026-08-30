# T-042 — Exit readability and Tile bounds overlay

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-041, T-011, T-009, T-017
- **Architecture contracts:** RM-ARC-015, RM-ARC-017
- **Requirements:** PA-TILE-009, PA-TILE-010, PA-UI-004, PA-MAP-003

## Goal
Make the current Tile's known exits readable during normal play, and provide an optional overlay showing logical bounds and exits without degrading the artwork.

## Scope
- Show known cardinal exits through HUD indicators, environment composition, or both.
- Render the exit knowledge states from T-017 distinctly (RM-ARC-015): a visible exit whose destination is
  unknown, a blocked or locked visible exit, and a connection already traversed must each read differently.
- Render a special transition, such as the Seal return portal, without presenting it as a cardinal exit.
- Implement a toggleable overlay drawing the Tile's logical bounds and exit positions.
- Ensure the overlay is optional and never permanently covers the artwork.
- Source exits from known state so undiscovered or concealed connections never appear.

## Out of scope
- The map screen (T-044).
- Known-entity overlays (T-104).

## Acceptance criteria
- [ ] Available cardinal exits are readable in normal play.
- [ ] Visible-unknown-destination, blocked, and traversed exits are visually distinguishable from each other.
- [ ] A special transition is not drawn as a cardinal exit.
- [ ] The bounds overlay toggles on and off and matches the Tile's logical bounds, including irregular shapes.
- [ ] No undiscovered exit is displayed.

## Verification
- Run the client on a rectangular and an irregular Tile; toggle the overlay and compare against the logical
  bounds; confirm an undiscovered exit is not shown; and confirm the three exit knowledge states and a
  special transition each render distinctly.

## Invariants to preserve
- Discovery-safe information only.
