# T-014 — Continuous intra-Tile movement

- **Phase:** 1 — World and Tile model
- **Depends on:** T-010
- **Requirements:** PA-TILE-002, PA-VIS-012, PA-TILE-008

## Goal
Move the Character continuously and gridlessly inside a Tile, respecting logical bounds and static collision.

## Scope
- Implement position and movement in continuous gameplay units within the Tile bounds.
- Support eight-directional input intent resolved into continuous motion.
- Resolve movement against bounds and static collision, including sliding along an obstacle rather than sticking.
- Keep the movement simulation deterministic for the same inputs and timestep.

## Out of scope
- Presentation and animation (T-039).
- Pathfinding to a target (T-015).
- Combat movement allowance (T-049, T-050).

## Acceptance criteria
- [ ] Movement is continuous and never snapped to a grid.
- [ ] Movement into an obstacle or beyond Tile bounds is prevented rather than clipped through.
- [ ] The same input sequence produces the same resulting position.

## Verification
- Tests: free movement, obstacle blocking, boundary clamping, determinism over a fixed input sequence.

## Invariants to preserve
- Exploration movement is never restricted to an underlying art grid.
