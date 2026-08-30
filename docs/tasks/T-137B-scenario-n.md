# T-137B — Scenario N: combat snapshot and live-edit boundaries

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-137A, T-091A, T-092
- **Architecture contracts:** RM-ARC-014, RM-ARC-022
- **Requirements:** PA-EDIT-002, PA-EDIT-003, PA-EDIT-004, PA-CTRL-006, PA-CTRL-008, PA-EXEC-023

## Goal
Prove outside-combat edits restart safely while combat edits remain frozen through stop/restart.

## Scope
### Exploration edit
- While automation is active outside combat, make a behavior-affecting edit to an active Weave.
- Verify Pending Restart, safe boundary, fresh runtime using edit, and no stale cursor/call frame.
- Rename only and verify no restart.

### Combat snapshot
- Begin combat with a snapshot, edit combat Weave and select another Rune Set.
- Verify active behavior unchanged and changes queued.
- Trigger manual takeover, Stop, and restart during the same encounter.
- Verify same snapshot/fresh activation.
- End combat and verify queued configuration activates.
- Repeat snapshot creation when automation is first started during combat.

## Acceptance criteria
- [ ] Active exploration edit applies through safe automatic restart.
- [ ] Unrelated or rename-only edits do not restart behavior.
- [ ] Combat edit/selection leave snapshot unchanged.
- [ ] Stop/restart uses same snapshot with no old execution state.
- [ ] Queued changes activate only after conclusion.
- [ ] Both snapshot creation timings work.
- [ ] UI/status distinguishes Pending Restart and Queued Until Combat Ends.

## Verification
- Automated integration tests plus client runs for both sections.

## Pass condition
Configuration changes apply only at their defined safe boundary.
