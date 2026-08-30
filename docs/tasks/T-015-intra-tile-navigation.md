# T-015 — Intra-Tile navigation to action range

- **Phase:** 1 — World and Tile model
- **Depends on:** T-014
- **Requirements:** PA-TILE-007, PA-TILE-008

## Goal
Given a target inside the current Tile, move the Character into the legal range required to act on it, with no author-supplied coordinates or footsteps.

## Scope
- Implement intra-Tile pathfinding around static collision to a target position or interaction range.
- Express the request as "reach legal action range of this target", never "walk to this pixel".
- Report a clear failure when no legal path exists or the target is unreachable.
- Keep this layer separate from inter-Tile route selection.

## Out of scope
- Choosing which target to approach (selectors, T-069).
- Combat movement legality and allowance (Phase 5).

## Acceptance criteria
- [ ] Navigation reaches legal interaction range of a target behind an obstacle by routing around it.
- [ ] An unreachable target produces an explicit failure with a reason, not a silent stall.
- [ ] No caller supplies pixel coordinates or individual footsteps.

## Verification
- Tests: path around an obstacle, already-in-range no-op, unreachable-target failure, irregular-Tile navigation.

## Invariants to preserve
- Intra-Tile pathing stays separate from inter-Tile route selection; a Rune chooses only intent, target, or direction.
