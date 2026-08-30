# T-129 — Scenario D: manual takeover and restart

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-128, T-092, T-079, T-027A
- **Architecture contracts:** RM-ARC-007
- **Requirements:** PA-CTRL-008, PA-CTRL-006, PA-EXEC-024, PA-EXEC-025

## Goal
Prove a conflicting manual command performs a full takeover, and that restarting builds a genuinely fresh runtime.

## Scope
Execute and verify the scenario end to end:

1. Start full automation while the Character is moving along a route.
2. Issue a conflicting manual movement command.
3. Automation stops completely and the command executes.
4. Move manually to another discovered Tile.
5. Start automation again.
6. The runtime starts fresh, attempts to return to the route start, and begins the route at its first step.

Also verify the combat variant: when the takeover happens during a committed automated combat action, only
that atomic action finishes, remaining Action Points and Movement Allowance are preserved, automation stops,
and control passes to the player for the rest of the turn.

Add an automated integration test asserting no stale runtime state survives.

## Acceptance criteria
- [ ] The conflicting command stops the entire runtime and then executes.
- [ ] Restart returns to the route start through known connections.
- [ ] The route begins at step one, not at the interrupted step.
- [ ] No Routine call stack or instruction position survives the stop.
- [ ] A takeover during a committed combat action finishes only that action.
- [ ] Remaining Action Points and Movement Allowance are preserved and handed to the player.

## Verification
- Automated integration test plus a client run. Record the exact result of each.

## Pass condition
No previous instruction pointer or Routine stack resumes.
