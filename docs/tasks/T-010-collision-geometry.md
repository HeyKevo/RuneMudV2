# T-010 — Collision geometry independent of artwork

- **Phase:** 1 — World and Tile model
- **Depends on:** T-009
- **Architecture contracts:** RM-ARC-016
- **Requirements:** PA-TILE-008, PA-VIS-008

## Goal
Give a Tile authored collision geometry separate from its sprites, so a tree blocks at the trunk rather than across its whole canopy.

## Scope
- Model static obstacle geometry owned by the Tile and authored independently of sprite bounds.
- Provide a blocking query reporting whether a point or footprint is legal and what blocks it.
- Support hazards and props that are visually present but non-blocking.
- Define the footprint shape type Entities will also use, so one representation serves static and dynamic
  blockers.
- Provide a registerable dynamic occupancy source seam alongside static geometry, and a combined blocking
  query that consults both. Entity footprints register through this seam in T-018; combat adds no second
  occupancy model.
- Raise an obstruction-change notification when static geometry or registered dynamic occupancy changes, so
  perception and navigation can refresh.

## Out of scope
- Entity definitions and footprint registration (T-018).
- Combat-specific occupancy legality, adjacency, and pass-through exceptions (T-053).
- Rendering and occlusion (T-037, T-038).

## Acceptance criteria
- [ ] Collision shapes are authored separately from sprite artwork and may differ from it.
- [ ] A blocking query reports both legality and the blocking source.
- [ ] A visually large prop can carry a small collision footprint, and the reverse.
- [ ] One footprint representation serves both static obstacles and future Entity occupancy.
- [ ] A registered dynamic occupancy source is consulted by the same combined blocking query as static
      geometry, with no separate code path.
- [ ] Changing static geometry or registered dynamic occupancy raises the obstruction-change notification.

## Verification
- Tests: divergent sprite and collision bounds, blocking query results, non-blocking decorative props,
  combined static-plus-dynamic blocking through one query using a fixture occupancy source, and
  obstruction-change notification on both static and dynamic change.

## Invariants to preserve
- Collision boundaries are independent of sprite artwork.
- Entity blocking is never a combat-only feature (RM-ARC-016).
