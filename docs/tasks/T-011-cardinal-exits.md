# T-011 — Cardinal exits and exit legality

- **Phase:** 1 — World and Tile model
- **Depends on:** T-008
- **Architecture contracts:** RM-ARC-015, RM-ARC-017
- **Requirements:** PA-TILE-004, PA-TILE-005, PA-TILE-010

## Goal
Model inter-Tile exits as logical cardinal connections capped at one per side, independent of how the transition is rendered.

## Scope
- Model an Exit as a logical connection with a direction (North, South, East, West), a destination Tile identity, and a destination entry point.
- Enforce at most one exit per cardinal direction per Tile, with a clear error on violation.
- Support an exit kind tag for ordinary cardinal presentation variants, specifically door, tunnel, path, and
  bridge. These affect presentation only, never connectivity semantics.
- Do not model stairs, portals, ladders, or other special transitions as purely visual cardinal variants.
  Preserve a separate special-transition extension point for non-cardinal or interactive transitions, and
  implement only the pre-alpha transitions actually required (RM-ARC-017).
- Support exits that are currently blocked or locked as state, distinct from not existing.
- Model exit knowledge states separately from destination knowledge (RM-ARC-015): no exit; visible or known
  exit; blocked or locked visible exit; destination unknown; destination known or discovered; connection
  traversed. A Character may know a North doorway exists without knowing where it leads.

## Out of scope
- Performing the transition (T-016).
- Recording and querying discovery state over the Map (T-017) and exit UI (T-042).
- The Seal Entrance return portal itself (T-112), which consumes the special-transition extension point.

## Acceptance criteria
- [ ] A Tile may declare zero to four exits and never two in the same direction.
- [ ] Adding a second North exit is rejected with a clear error.
- [ ] Exit kind does not change how connectivity is resolved.
- [ ] "No exit in this direction" and "exit exists but is blocked" are distinguishable.
- [ ] A visible exit whose destination is unknown is representable and distinct from an undiscovered exit
      and from a traversed connection.
- [ ] A blocked visible exit is distinguishable from an unknown-destination exit.
- [ ] The Seal return portal is representable through the special-transition extension point without
      inventing a false cardinal direction.
- [ ] Adding a future non-cardinal transition kind requires no change to the ordinary cardinal exit model.

## Verification
- Tests: cap enforcement, zero-exit Tile, four-exit Tile, exit-kind independence, blocked versus absent,
  visible exit with unknown destination, blocked visible exit, and a Seal return portal represented without
  a cardinal direction.

## Invariants to preserve
- Cardinal exits are logical connections independent of rendering.
- Do not permanently define every stair, portal, or ladder as a visual variant of a cardinal exit.
