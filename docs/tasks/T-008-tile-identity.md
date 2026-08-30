# T-008 — Tile identity, name, and description

- **Phase:** 1 — World and Tile model
- **Depends on:** T-006
- **Requirements:** PA-TILE-001, PA-TILE-011, PA-WORLD-002

## Goal
Introduce the Tile as the single discrete MUD-room-like gameplay location, with stable identity and player-readable naming, independent of any art or grid concern.

## Scope
- Define the Tile domain type with a stable identity, a player-readable name, and an optional concise location description.
- Define the Tile template/definition versus Tile instance split so authored Overworld Tiles and generated Seal Tiles share one model.
- Provide lookup of a Tile by identity.

## Out of scope
- Geometry (T-009), collision (T-010), exits (T-011), contents (T-013).

## Acceptance criteria
- [ ] A Tile has a stable identity that survives placement in either an authored or a generated Map.
- [ ] A Tile exposes a player-readable name and optional description.
- [ ] Nothing in the Tile type refers to pixel dimensions, sprites, or grid cells.

## Verification
- Tests: identity stability, name/description exposure, and absence of any rendering dependency.

## Invariants to preserve
- A Tile is one discrete room-like context, not an art-grid cell.
- The Overworld and Seals use the same Tile model.
