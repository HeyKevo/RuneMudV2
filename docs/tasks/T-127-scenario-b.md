# T-127 — Scenario B: manual movement with automated Reflexes

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-126, T-092, T-119
- **Architecture contracts:** RM-ARC-007
- **Requirements:** PA-CTRL-007, PA-CTRL-008, PA-CTRL-009, PA-CORE-003

## Goal
Prove assisted play and the boundary between nonconflicting manual movement and full takeover.

## Scope
Run two explicit cases with a Rune Set that has no Movement Focus and has Hostile, Iron, and Low Health Reflexes.

### Case 1 — Nonconflicting assisted play

1. Start automation while no automated action currently claims Movement.
2. Move between Tiles manually.
3. Enter a Tile containing a hostile and Iron.
4. Hostile Reflex engages/resolves combat; Iron Reflex mines; manual traversal remains available between automated activities.
5. Confirm automation remains Active throughout this case.

### Case 2 — Conflicting takeover

1. Trigger Mine Target so its automated navigation currently claims Movement.
2. Issue manual movement.
3. Confirm the conflict stops the full runtime at the safe boundary and then the manual command executes.
4. Confirm automation is Off after this case until explicitly restarted.

## Acceptance criteria
- [ ] Case 1 manual movement does not stop unrelated automation.
- [ ] Hostile and Iron behavior execute in deterministic priority order through normal Engage/Routine paths.
- [ ] Automation remains Active throughout Case 1.
- [ ] Case 2 detects the active Movement claim even without a Movement Focus.
- [ ] Case 2 stops automation and executes the legal manual command after the safe boundary.
- [ ] Automation is Off at the end of Case 2.
- [ ] Conflict is based on active claims, not configured Weave categories.

## Verification
- Automated integration tests for both cases plus client runs; record exact results separately.

## Pass condition
Assisted movement remains active when nonconflicting; a real control conflict produces full manual takeover.
