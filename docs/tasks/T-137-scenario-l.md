# T-137 — Scenario L: save and reload

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-136, T-124A
- **Architecture contracts:** RM-ARC-001, RM-ARC-009, RM-ARC-013, RM-ARC-015
- **Requirements:** PA-SAVE-002, PA-SAVE-003, PA-SET-002, PA-RUNE-007

## Goal
Prove the full persistence contract across every system the pre-alpha builds.

## Scope
Execute and verify the scenario end to end:

1. Create custom Weaves and a named Rune Set.
2. Gain Skill experience, Items, and a limited-use Rune count.
3. Generate a Seal.
4. Save and close.
5. Reload.

Perform the save and the reload through the player-facing Save and Load controls, not a debug command.

Verify the required state is restored coherently, automation is Off, and the selected Rune Set remains
available to start. Verify additionally that:

- authored stable IDs survive;
- Routine and Focus references survive a rename made before saving;
- the Reaction ownership policy survives;
- visible exits with unknown destinations remain distinct from discovered connections;
- durable respawn timer state restores through the simulation clock rather than restarting or firing
  immediately.

Add an automated integration test covering the full round trip.

## Acceptance criteria
- [ ] Custom Weaves and the named Rune Set restore with structure and priorities intact.
- [ ] Skill experience, Items, and remaining Rune charges restore.
- [ ] The generated Seal restores to the same Map from its identity.
- [ ] Automation loads Off with the selected Rune Set preserved.
- [ ] Authored stable IDs survive, and a rename made before saving leaves callers valid afterward.
- [ ] The Reaction ownership policy survives the round trip.
- [ ] A visible exit with an unknown destination restores as exactly that.
- [ ] A pending respawn restores through the simulation clock without restarting or firing immediately.
- [ ] Save and reload are exercised through player-facing controls.
- [ ] Starting automation after reload produces a fresh runtime.

## Verification
- Automated integration test plus a client run through a real save, close, and reload. Record the exact result of each.

## Pass condition
The required state is restored coherently, automation is Off, and the selected Rune Set remains available to start.
