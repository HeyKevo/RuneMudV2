# T-014 — Continuous intra-Tile movement

- **Phase:** 1 — World and Tile model
- **Depends on:** T-010
- **Architecture contracts:** RM-ARC-016
- **Requirements:** PA-TILE-002, PA-VIS-012, PA-TILE-008

## Goal
Move the Character continuously and gridlessly inside a Tile, respecting logical bounds and static collision.

## Scope
- Implement position and movement in continuous gameplay units within the Tile bounds.
- Support eight-directional input intent resolved into continuous motion.
- Resolve movement against Tile bounds, static collision, and dynamic Entity occupancy together through the
  combined blocking query from T-010, including sliding along an obstacle rather than sticking.
- Treat a dynamic blocker exactly like a static one for legality; exploration movement never passes through
  a blocking Entity unless an explicit capability permits it (RM-ARC-016).
- Keep the movement simulation deterministic for the same inputs and timestep.

## Out of scope
- Presentation and animation (T-039).
- Entity definitions and footprint registration (T-018); this task uses a fixture occupancy source.
- Pathfinding and replanning around a blocker (T-015).
- Combat movement allowance (T-049, T-050).

## Acceptance criteria
- [ ] Movement is continuous and never snapped to a grid.
- [ ] Movement into an obstacle or beyond Tile bounds is prevented rather than clipped through.
- [ ] Movement into a registered dynamic blocker is prevented by the same combined check as static collision.
- [ ] Bounds, static collision, and dynamic occupancy are resolved in one legality path, not three.
- [ ] The same input sequence produces the same resulting position.

## Verification
- Tests: free movement, obstacle blocking, boundary clamping, dynamic-blocker blocking through a fixture
  occupancy source, single combined legality path, and determinism over a fixed input sequence.

## Invariants to preserve
- Exploration movement is never restricted to an underlying art grid.
- Entity blocking applies during exploration, not only in combat.
