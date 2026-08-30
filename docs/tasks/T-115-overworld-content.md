# T-115 — Authored Overworld content

- **Phase:** 11 — Representative content
- **Depends on:** T-044, T-024, T-025
- **Requirements:** PA-WORLD-001, PA-TILE-001, PA-TILE-003, PA-SEAL-005

## Goal
Author the small Overworld that proves the world model and supports every acceptance scenario.

## Scope
- Author connected Tiles including at minimum a settlement, workshop, or safe starting Tile; a road or path Tile; an outdoor resource Tile; and an interior, cave, or mine Tile.
- Include at least one small Tile, one corridor-like Tile, one irregular or obstacle-rich Tile, and one large enough for multi-enemy combat.
- Include at least one transition between distinctly sized Tiles.
- Place at least one Iron Node, one chest, and a Seal creation point.
- Give every Tile a readable name and a concise description.
- Ensure the Tile layout supports the required four-step cardinal mining route.

## Out of scope
- Final art production and world scale.

## Acceptance criteria
- [ ] All four location types exist and are connected.
- [ ] All four size and shape categories are represented.
- [ ] A transition between distinctly sized Tiles works correctly.
- [ ] An Iron Node, a chest, and a Seal creation point are reachable.
- [ ] A cardinal route of North, East, South, West returns to its start.

## Verification
- Run the client and walk the full Overworld, confirming each Tile type, the size transition, the placed content, and the closed route.

## Invariants to preserve
- The Overworld is an authored persistent game world, not a menu or staging screen.
