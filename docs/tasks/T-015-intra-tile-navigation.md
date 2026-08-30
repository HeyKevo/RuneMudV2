# T-015 — Intra-Tile navigation to action range

- **Phase:** 1 — World and Tile model
- **Depends on:** T-014
- **Architecture contracts:** RM-ARC-008, RM-ARC-016
- **Requirements:** PA-TILE-007, PA-TILE-008

## Goal
Given a target inside the current Tile, move the Character into the legal range required to act on it, with no author-supplied coordinates or footsteps.

## Scope
- Implement intra-Tile pathfinding around static collision and dynamic Entity occupancy to a target position
  or interaction range.
- Express the request as "reach legal action range of this target", never "walk to this pixel".
- Replan around a blocking Entity that moves, rather than failing on first contact.
- Report a clear soft failure with a reason when no legal path exists or the target is unreachable. A
  dynamic obstruction is a soft failure by default and is never classified as Movement Stop unless the
  caller explicitly marked the objective hard (RM-ARC-008).
- Keep this layer separate from inter-Tile route selection.

## Out of scope
- Choosing which target to approach (selectors, T-069).
- Entity definitions and footprint registration (T-018); this task uses a fixture occupancy source.
- Movement Stop escalation policy (T-029, T-087).
- Combat movement legality and allowance (Phase 5).

## Acceptance criteria
- [ ] Navigation reaches legal interaction range of a target behind an obstacle by routing around it.
- [ ] An unreachable target produces an explicit soft failure with a reason, not a silent stall.
- [ ] Navigation routes around a blocking Entity where a legal path exists.
- [ ] A blocking Entity that moves causes a replan rather than a permanent failure.
- [ ] A dynamic obstruction never produces a hard Movement Stop from this layer.
- [ ] No caller supplies pixel coordinates or individual footsteps.

## Verification
- Tests: path around a static obstacle, path around a dynamic blocker, replanning when a blocker moves,
  already-in-range no-op, unreachable-target soft failure, absence of hard-stop escalation from this layer,
  and irregular-Tile navigation.

## Invariants to preserve
- Intra-Tile pathing stays separate from inter-Tile route selection; a Rune chooses only intent, target, or direction.
- A temporary dynamic blockage is not automatically a hard Movement Stop.
