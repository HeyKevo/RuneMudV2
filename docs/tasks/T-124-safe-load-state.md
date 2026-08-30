# T-124 — Safe load state and out-of-combat save boundary

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-123, T-079
- **Architecture contracts:** RM-ARC-023
- **Requirements:** PA-SAVE-003, PA-SAVE-004, PA-EXEC-023, PA-CTRL-006

## Goal
Guarantee every save occurs outside combat and every load restores a coherent manual exploration state.

## Scope
- Permit Save only when no encounter is active.
- Disable/reject Save for the entire combat duration, including between turns and during Reaction windows, with a specific reason.
- Do not defer a requested combat save into an ambiguous later state; the player may save after combat ends.
- Load with automation Off and selected Rune Set preserved.
- Restore no runtime activation, Focus progress, call frame, pending manual combat-command intent, combat snapshot, queued selection, encounter, initiative, AP/Movement, or Reaction opportunity.
- Starting automation after load performs a fresh Known State scan/runtime Start.
- If the application closes during combat, load the last valid out-of-combat save.

## Out of scope
- Mid-combat save/resume.

## Acceptance criteria
- [ ] Save is allowed outside combat and unavailable at every point during combat.
- [ ] The reason is clear and no partial/deferred save is created.
- [ ] Load restores exploration with automation Off and selected set preserved.
- [ ] No runtime, pending command, or encounter state is restored.
- [ ] Starting automation after load is fresh.
- [ ] Closing during combat leaves the last valid save loadable.

## Verification
- Tests: save outside combat, rejection between turns/mid-action/Reaction, no deferred file, load state, fresh Start, and simulated close during combat.

## Invariants to preserve
- Pre-alpha persistence has one unambiguous boundary: no active encounter.
