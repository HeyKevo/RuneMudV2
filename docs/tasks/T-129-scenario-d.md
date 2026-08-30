# T-129 — Scenario D: manual takeover and fresh restart

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-128, T-092, T-079, T-027B, T-047B
- **Architecture contracts:** RM-ARC-007, RM-ARC-021, RM-ARC-025
- **Requirements:** PA-CTRL-008, PA-CTRL-006, PA-EXEC-024, PA-EXEC-025

## Goal
Prove conflicting input stops automation at the defined boundary and a later Start has no stale activation state.

## Scope
- During automated route movement, issue conflicting manual movement.
- Verify UI/runtime enter Stopping immediately; no new automatic action begins.
- If uncommitted, cancel immediately; if committed, finish that atomic action with its real result.
- Reach Off, execute the legal manual command, move to another discovered Tile, and Start again.
- Verify fresh runtime returns to route start and begins step one.
- Repeat during the Character's committed automated combat action; preserve remaining turn resources after action completion.
- During another actor's turn, queue a manual ordinary command. Verify no premature execution/cost, then at the Character turn verify the legal intent wins before automatic ordinary-action selection, triggers takeover, and executes. Also verify an invalidated queued intent clears without takeover.

## Acceptance criteria
- [ ] Stopping begins immediately and prevents new automatic selection.
- [ ] Uncommitted and committed action cases follow their distinct rules.
- [ ] Manual command executes after legal safe boundary.
- [ ] Restart returns to route start and step one.
- [ ] No call frame/cursor survives.
- [ ] Combat takeover preserves remaining AP/Movement.
- [ ] A legal out-of-turn intent is deferred, then wins at the legal turn boundary and triggers takeover before automatic selection.
- [ ] An invalidated pending intent clears without cost or unnecessary takeover.

## Verification
- Automated tests plus client runs for all variants.

## Pass condition
Stop/restart is fresh and committed action outcomes remain truthful.
