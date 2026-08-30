# T-044 — Tile graph map screen

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-017, T-041
- **Requirements:** PA-MAP-001, PA-MAP-002, PA-MAP-003

## Goal
Give the player a map showing discovered Tiles and their known cardinal connections, with the current Tile clearly marked.

## Scope
- Render the known Tile graph from T-017, laid out by cardinal relationships.
- Clearly identify the Character's current Tile.
- Render Tile names for discovered Tiles.
- Use the same screen for Overworld and Seal Maps.

## Out of scope
- Route authoring on the map.
- Fog-of-war and Shroud design, which is deferred.

## Acceptance criteria
- [ ] Only discovered Tiles and connections appear.
- [ ] The current Tile is unambiguously marked.
- [ ] The map works for both an authored Map and a generated Seal Map.

## Verification
- Run the client, explore several Tiles, and confirm the map grows with discovery and never shows undiscovered Tiles.

## Invariants to preserve
- The map must not reveal hidden Tiles, concealed actors, or undiscovered information.
