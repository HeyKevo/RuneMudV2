# T-036 — Layered environment rendering and free prop placement

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-035, T-009
- **Requirements:** PA-VIS-002, PA-VIS-005, PA-VIS-006, PA-VIS-011

## Goal
Render a Tile as layered terrain plus freely positioned props, with no requirement that visible objects align to a gameplay grid.

## Scope
- Implement terrain layers and a prop layer whose objects sit at arbitrary positions within the Tile.
- Support visible vertical or raised-looking surfaces: building walls, cliff faces, cave walls, tree trunks, doors, bridges.
- Preserve crisp pixel-art rendering, correct pixel density, and no unintended filtering or scaling artifacts.
- Drive rendering from Tile data so an authored Tile and a generated Tile render through the same path.

## Out of scope
- Depth sorting (T-037) and occlusion (T-038).
- Final art production.

## Acceptance criteria
- [ ] Props render at arbitrary positions, unconstrained by any grid.
- [ ] Vertical surfaces are visible while gameplay stays two-dimensional.
- [ ] Pixel art renders crisply at supported zoom levels.

## Verification
- Run the client on a Tile containing off-grid props and a vertical surface; confirm placement and crispness.

## Invariants to preserve
- Pixel-art construction units do not constrain gameplay Tile dimensions.
