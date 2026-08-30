# T-127 — Scenario B: manual movement with automated Reflexes

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-126, T-092, T-119
- **Requirements:** PA-CTRL-007, PA-CTRL-009, PA-CORE-003

## Goal
Prove an assisted configuration: the player drives traversal while selected automation handles current-state responses.

## Scope
Execute and verify the scenario end to end:

1. Equip a Rune Set with no Movement Focus.
2. Enable the Hostile Detected, Iron Detected, and Low Health Reflexes.
3. Start automation.
4. Move the Character between Tiles manually.
5. Enter a Tile containing Iron and a hostile.
6. Automation detects the hostile, resolves combat through the configured Routine, detects Iron, and mines it.
7. Manual Tile movement remains available throughout.

Add an automated integration test covering the control-state behavior.

## Acceptance criteria
- [ ] Manual Tile movement never stops the runtime in this configuration.
- [ ] Both Reflexes fire in priority order on entering the Tile.
- [ ] Combat resolves through the configured Routine and mining follows.
- [ ] Automation remains active for the whole scenario.

## Verification
- Automated integration test plus a client run. Record the exact result of each.

## Pass condition
The player controls traversal while selected automation handles current-state responses.
