# T-010 — Collision geometry independent of artwork

- **Phase:** 1 — World and Tile model
- **Depends on:** T-009
- **Requirements:** PA-TILE-008, PA-VIS-008

## Goal
Give a Tile authored collision geometry separate from its sprites, so a tree blocks at the trunk rather than across its whole canopy.

## Scope
- Model static obstacle geometry owned by the Tile and authored independently of sprite bounds.
- Provide a blocking query reporting whether a point or footprint is legal and what blocks it.
- Support hazards and props that are visually present but non-blocking.

## Out of scope
- Entity occupancy blocking (T-053).
- Rendering and occlusion (T-037, T-038).

## Acceptance criteria
- [ ] Collision shapes are authored separately from sprite artwork and may differ from it.
- [ ] A blocking query reports both legality and the blocking source.
- [ ] A visually large prop can carry a small collision footprint, and the reverse.

## Verification
- Tests: divergent sprite and collision bounds, blocking query results, non-blocking decorative props.

## Invariants to preserve
- Collision boundaries are independent of sprite artwork.
