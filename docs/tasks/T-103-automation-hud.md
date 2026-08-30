# T-103 — Automation status HUD and master Start/Stop control

- **Phase:** 8 — Authoring UX
- **Depends on:** T-102, T-079, T-091A, T-041
- **Architecture contracts:** RM-ARC-007, RM-ARC-022
- **Requirements:** PA-UI-007, PA-UI-008, PA-UI-009, PA-UI-010, PA-CTRL-004

## Goal
Keep automation state and current behavior legible, with Start and Stop immediately accessible from normal play.

## Scope
- Always show Off, Active, or Stopping.
- Show the selected Rune Set even while Off, plus current Focus/Reflex/Routine/rule/action/result while Active.
- When Off and a valid set is selected, provide immediate Start from the gameplay HUD.
- When no valid set is selected, provide a one-action route to select/create one and explain why Start is unavailable.
- When Active, provide immediate Stop. Change UI to Stopping as soon as requested; block new automated actions; display Off after any committed atomic action finishes.
- Show Pending Restart and Queued Until Combat Ends states from T-091A.
- Keep this a summary, not the raw trace.

## Out of scope
- Full trace panel (T-106).

## Acceptance criteria
- [ ] Automation state and selected set are always visible.
- [ ] Start is immediately accessible from normal gameplay when valid.
- [ ] Invalid/no-set Start explains the reason and provides direct navigation to Rune Set management.
- [ ] Current behavior summary updates live.
- [ ] Stop changes to Stopping immediately, no new automatic action begins, and Off appears after the safe boundary.
- [ ] Pending/queued configuration status is visible.

## Verification
- Client run through Off->Start->Active, behavior changes, edit-driven Pending Restart, combat queue, and Stop during pending and committed actions.

## Invariants to preserve
- “Immediate Stop” never means rolling back a committed atomic effect.
