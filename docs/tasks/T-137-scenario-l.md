# T-137 — Scenario L: save and reload

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-136, T-124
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

Verify the required state is restored coherently, automation is Off, and the selected Rune Set remains available to start. Add an automated integration test covering the full round trip.

## Acceptance criteria
- [ ] Custom Weaves and the named Rune Set restore with structure and priorities intact.
- [ ] Skill experience, Items, and remaining Rune charges restore.
- [ ] The generated Seal restores to the same Map from its identity.
- [ ] Automation loads Off with the selected Rune Set preserved.
- [ ] Starting automation after reload produces a fresh runtime.

## Verification
- Automated integration test plus a client run through a real save, close, and reload. Record the exact result of each.

## Pass condition
The required state is restored coherently, automation is Off, and the selected Rune Set remains available to start.
