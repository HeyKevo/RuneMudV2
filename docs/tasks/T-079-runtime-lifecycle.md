# T-079 — Automation Runtime lifecycle

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-078, T-027B
- **Architecture contracts:** RM-ARC-007, RM-ARC-021, RM-ARC-022
- **Requirements:** PA-CTRL-004, PA-CTRL-005, PA-CTRL-006, PA-EXEC-023, PA-EXEC-024

## Goal
Start, stop, and restart automation predictably, with no restoration of discarded execution state.

## Scope
- Start: construct a fresh runtime, load the selected valid Rune Set/effective configuration, scan current Known State, initialize the current Focus logical state, and begin at entry behavior.
- Stop: enter Stopping immediately, prevent any new automatic action, cancel uncommitted work, allow one committed atomic action to finish, enter Off, and discard all activation cursors/call frames/Reflex positions/Focus progress.
- Provide master lifecycle commands and queryable Off, Active, and Stopping states.
- Ensure a later Start never restores a previous Routine frame or graph cursor.
- Provide a restart primitive consumed by T-091A that uses the same stop boundary and then starts fresh.
- Trace lifecycle transitions and reasons.

## Out of scope
- Event scheduling/evaluation (T-080).
- Live-edit classification (T-091A).
- HUD presentation (T-103).

## Acceptance criteria
- [ ] Start always builds a fresh runtime from current state.
- [ ] Stop blocks new automatic actions immediately and reaches Off after any committed atomic action finishes.
- [ ] No automatic action begins after Stop is requested.
- [ ] All activation/call/route-progress state is discarded at Off.
- [ ] Restart uses the same boundary and never restores discarded state.
- [ ] States and reasons are traced.

## Verification
- Tests: fresh Start, stop with no action, pending action, committed action, no post-request selection, complete state discard, and restart.

## Invariants to preserve
- Runtime execution state is transient and never saved.
