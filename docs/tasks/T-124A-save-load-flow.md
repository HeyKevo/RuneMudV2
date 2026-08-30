# T-124A — Player save/load flow

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-124
- **Architecture contracts:** RM-ARC-023
- **Requirements:** PA-SAVE-001, PA-SAVE-003, PA-SAVE-004, PA-UI-006

## Goal
Expose real player-facing Save/Load controls and the explicit no-combat save boundary.

## Scope
- Provide Save/Load in the shipped client.
- Show accurate last-save status.
- Report write failure and corrupt/unreadable save without partial load/write.
- Show automation Off after load with selected Rune Set ready.
- Disable Save whenever combat is active and explain `Cannot save during combat`; enable it after conclusion.
- Do not show a misleading “save after this turn/action” queue.

## Out of scope
- Schema/state contents (T-120 to T-123).

## Acceptance criteria
- [ ] Save/Load work without debug UI.
- [ ] Last-save status is accurate.
- [ ] Write failure leaves no partial save; corrupt load is refused clearly.
- [ ] Load shows automation Off and selected set.
- [ ] Save is disabled throughout combat and re-enabled afterward with a clear reason.

## Verification
- Client run: save/load, force write/corrupt failures, attempt Save at several combat phases, conclude combat, and save successfully.

## Invariants to preserve
- No player-facing path creates a mid-combat pre-alpha save.
