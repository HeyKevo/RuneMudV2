# T-016 — Tile transition and entry placement

- **Phase:** 1 — World and Tile model
- **Depends on:** T-011, T-014
- **Requirements:** PA-TILE-005, PA-TILE-011, PA-EXEC-003

## Goal
Move the Character across a cardinal exit into the connected Tile, place them at the corresponding entry point, and update current-Tile identity.

## Scope
- Implement the transition: leave the current Tile, enter the destination, place the Character at the destination entry point, update current-Tile state.
- Emit a Tile Entered event that later drives automation evaluation and discovery.
- Reject a transition through a direction with no exit, or through a blocked exit, with a distinct reason for each.
- Ensure Tile-local content queries reflect the new Tile immediately after transition.

## Out of scope
- Transition visual effects (deferred by specification section 21).
- Automation response to the event (T-080).

## Acceptance criteria
- [ ] Crossing an exit changes current-Tile identity and positions the Character at the destination entry point.
- [ ] A Tile Entered event is emitted exactly once per transition.
- [ ] A missing-exit transition fails with a reason distinct from a blocked-exit failure.

## Verification
- Tests: successful transition and placement, single event emission, missing-exit failure, blocked-exit failure, content queries reflecting the new Tile.

## Invariants to preserve
- The player must understand that the current Tile changed.
