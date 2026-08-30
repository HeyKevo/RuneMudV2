# T-011 — Cardinal exits and exit legality

- **Phase:** 1 — World and Tile model
- **Depends on:** T-008
- **Requirements:** PA-TILE-004, PA-TILE-005, PA-TILE-010

## Goal
Model inter-Tile exits as logical cardinal connections capped at one per side, independent of how the transition is rendered.

## Scope
- Model an Exit as a logical connection with a direction (North, South, East, West), a destination Tile identity, and a destination entry point.
- Enforce at most one exit per cardinal direction per Tile, with a clear error on violation.
- Support an exit kind tag (door, tunnel, path, stair, bridge, portal) that affects presentation only, never connectivity semantics.
- Support exits that are currently blocked or locked as state, distinct from not existing.

## Out of scope
- Performing the transition (T-016).
- Discovery state (T-017) and exit UI (T-042).

## Acceptance criteria
- [ ] A Tile may declare zero to four exits and never two in the same direction.
- [ ] Adding a second North exit is rejected with a clear error.
- [ ] Exit kind does not change how connectivity is resolved.
- [ ] "No exit in this direction" and "exit exists but is blocked" are distinguishable.

## Verification
- Tests: cap enforcement, zero-exit Tile, four-exit Tile, exit-kind independence, blocked versus absent.

## Invariants to preserve
- Cardinal exits are logical connections independent of rendering.
