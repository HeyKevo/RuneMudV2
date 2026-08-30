# T-086 — Route-based Movement Focus

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-085, T-029, T-017
- **Architecture contracts:** RM-ARC-008, RM-ARC-015, RM-ARC-021
- **Requirements:** PA-EXEC-025, PA-EXEC-026, PA-WEAVE-004, PA-WEAVE-005

## Goal
Implement the representative cardinal route Focus with clear logical progress, interruption behavior, and fresh restart semantics.

## Scope
- Model a route start plus ordered cardinal steps and repetition.
- Track route cursor only as transient Focus logical objective state for the current runtime, not as a graph instruction pointer or save field.
- On normal Reflex/Routine completion, reevaluate the Focus from entry and derive the next route action from current Tile plus route logical state.
- On Automation Stop, discard route progress.
- On fresh Start away from route start, attempt known legal return to start, then begin step one.
- Allow uncertain future exits in the authored route; runtime resolves them.
- Mark required route steps and route-start return as hard movement intents.

## Out of scope
- Movement Stop state (T-087).
- Smarter nearest-route-point restart policies.

## Acceptance criteria
- [ ] The route follows its ordered steps and repeats.
- [ ] A normal Reflex interruption/Return continues the correct logical route without resuming an old graph node.
- [ ] Stop discards route progress.
- [ ] Restart away from start returns to start and begins at step one.
- [ ] Unknown future directions validate and resolve at runtime.
- [ ] Required route movement is marked hard.

## Verification
- Tests: complete route loop, Reflex interruption, Stop/start reset, return-to-start, uncertain exit, and hard intent classification.

## Invariants to preserve
- Route logical progress exists only for the current runtime and is never persisted.
