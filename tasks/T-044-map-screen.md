# T-044 — Tile graph map screen

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-017, T-041
- **Architecture contracts:** RM-ARC-015
- **Requirements:** PA-MAP-001, PA-MAP-002, PA-MAP-003

## Goal
Give the player a map showing discovered Tiles and their known cardinal connections, with the current Tile clearly marked.

## Scope
- Render the known Tile graph from T-017, laid out by cardinal relationships.
- Render the three exit knowledge states distinctly (RM-ARC-015). A visible exit whose destination is
  unknown appears as a stub leading into unknown space; it must not imply or reveal a destination Tile.
- Clearly identify the Character's current Tile.
- Render Tile names for discovered Tiles.
- Use the same screen for Overworld and Seal Maps.

## Out of scope
- Route authoring on the map.
- Fog-of-war and Shroud design, which is deferred.

## Acceptance criteria
- [ ] Only discovered Tiles and known connections appear.
- [ ] A visible exit with an unknown destination shows as a stub, revealing no destination Tile.
- [ ] Visible-unknown, destination-known, and traversed connections are visually distinguishable.
- [ ] The current Tile is unambiguously marked.
- [ ] The map works for both an authored Map and a generated Seal Map.

## Verification
- Run the client, explore several Tiles, and confirm the map grows with discovery, never shows undiscovered
  Tiles, and renders an unexplored exit stub without revealing what is beyond it.

## Invariants to preserve
- The map must not reveal hidden Tiles, concealed actors, or undiscovered information.
