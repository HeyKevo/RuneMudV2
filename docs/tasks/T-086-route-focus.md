# T-086 — Movement Focus routes and route start return

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-084, T-029, T-017
- **Requirements:** PA-EXEC-025, PA-WEAVE-005, PA-EXEC-028, PA-VALID-003

## Goal
Implement the route-based Movement Focus, including returning to the route start when automation begins away from it.

## Scope
- Define a route as an ordered sequence of cardinal steps with a defined route start, configured in the Rune Set.
- On start away from the route start, travel back to it using known legal Tile connections, then begin the route at its first step.
- Loop the route through normal repeated reevaluation rather than a general loop Rune.
- Allow a route to contain a direction not yet known to exist; resolve it at runtime.
- Trace route progress, the return-to-start attempt, and each step.

## Out of scope
- Movement Stop escalation (T-087).
- The route configuration UI (T-097).

## Acceptance criteria
- [ ] A route executes its steps in order and repeats.
- [ ] Starting away from the route start triggers a return through known connections, then a start at step one.
- [ ] A route containing an unexplored direction saves successfully and resolves at runtime.
- [ ] Route progress is traced.

## Verification
- Tests: ordered execution and repetition, return-to-start from an off-route Tile, an unexplored-direction route saving, and trace content.

## Invariants to preserve
- Restarting always begins the route from its first step, never from a remembered position.
