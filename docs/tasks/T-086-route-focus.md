# T-086 — Movement Focus routes and route start return

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-084, T-029, T-017
- **Architecture contracts:** RM-ARC-008, RM-ARC-015
- **Requirements:** PA-EXEC-025, PA-WEAVE-005, PA-EXEC-028, PA-VALID-003

## Goal
Implement the route-based Movement Focus, including returning to the route start when automation begins away from it.

## Scope
- Define a route as an ordered sequence of cardinal steps with a defined route start, configured in the Rune Set.
- On start away from the route start, travel back to it using known legal Tile connections whose destinations
  are known, then begin the route at its first step.
- Mark route steps and the route-start return as hard movement objectives, and mark all other movement issued
  by this Focus soft by default, using the intent categories from T-029 (RM-ARC-008).
- Loop the route through normal repeated reevaluation rather than a general loop Rune.
- Allow a route to contain a direction not yet known to exist, or one whose destination is unknown; resolve it
  at runtime against actual state (RM-ARC-015).
- Trace route progress, the return-to-start attempt, and each step.

## Out of scope
- Movement Stop escalation (T-087).
- The route configuration UI (T-097).

## Acceptance criteria
- [ ] A route executes its steps in order and repeats.
- [ ] Starting away from the route start triggers a return through known connections, then a start at step one.
- [ ] A route containing an unexplored direction saves successfully and resolves at runtime.
- [ ] A route step through a visible exit whose destination is unknown is attempted and resolved at runtime.
- [ ] Route steps and route-start return are marked hard; other movement from this Focus is soft.
- [ ] Route progress is traced.

## Verification
- Tests: ordered execution and repetition, return-to-start from an off-route Tile, an unexplored-direction route saving, and trace content.

## Invariants to preserve
- Restarting always begins the route from its first step, never from a remembered position.
