# T-124A — Player save/load flow

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-124
- **Requirements:** PA-SAVE-001, PA-SAVE-003, PA-SAVE-004, PA-UI-006

## Goal
Give the player real Save and Load controls, so the persistence contract is exercised the way a player would
actually exercise it.

## Scope
- Provide in-client Save and Load controls, reachable without a debug interface.
- Show last-save status so the player knows what state they would return to.
- Report a save failure clearly, with a reason, and without leaving a half-written save.
- Report a corrupt or unreadable save clearly, and never load a broken state from it.
- Present that automation is Off after loading, with the selected Rune Set preserved and ready to start.
- Respect the combat save boundary from T-124, explaining why saving is unavailable when it is.

## Out of scope
- Save schema and section contents (T-120 to T-123).
- Load-state and boundary rules themselves (T-124).

## Acceptance criteria
- [ ] Save and Load are usable from the shipped client with no debug interface.
- [ ] Last-save status is visible and accurate.
- [ ] A forced save failure reports a reason and leaves no partial save.
- [ ] A corrupted save file reports clearly and does not load a broken state.
- [ ] After loading, the client shows automation Off with the selected Rune Set preserved.
- [ ] Attempting to save at a disallowed combat moment explains why.

## Verification
- Client run: save, reload, and confirm the automation-off presentation; corrupt the file and confirm the
  error; force a write failure and confirm no partial save; attempt a save mid-combat action.

## Invariants to preserve
- Automation loads Off while preserving the selected Rune Set.
- A transient Automation Runtime is never restored as running execution.
