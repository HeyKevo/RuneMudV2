# T-119 — Starter Weaves and Rune Sets

- **Phase:** 11 — Representative content
- **Depends on:** T-118, T-102, T-086
- **Architecture contracts:** RM-ARC-021, RM-ARC-022
- **Requirements:** PA-SET-004, PA-WEAVE-005, PA-WEAVE-013, PA-UX-001

## Goal
Ship editable starter configurations that demonstrate manual-assisted and full automation without privileged code.

## Scope
- Author Mining Route Focus: route start plus North, East, South, West, repeat.
- Author Reflexes:
  - Hostile Detected at high priority -> Engage Nearest Known Hostile through the shared Engage Action Rune;
  - Combat Started/on Character Turn -> call Standard Combat Routine;
  - Iron Detected -> call Mine Target;
  - Low Health -> configured recovery action with resource condition.
- Author Mine Target Routine: select nearest known available Iron Node, navigate softly into range, Mine, Return.
- Author Standard Combat Routine using the representative tactical priority rules and End Turn fallback.
- Author at least two Rune Sets: no Movement Focus with Reflexes, and full automation.
- Make starters editable/deletable like player-authored content and ensure edits apply through T-091A.

## Out of scope
- Final threshold/balance values.

## Acceptance criteria
- [ ] Hostile detection selects Engage and combat starts through the normal action path.
- [ ] Standard Combat executes only after an encounter/turn exists.
- [ ] Mining and combat Routines return correctly and the Focus reevaluates.
- [ ] Both Rune Sets are selectable and demonstrate assisted/full automation.
- [ ] Starters are editable/deletable when lifecycle rules permit, with no hard-coded IDs in gameplay logic.

## Verification
- Client runs with both sets, including hostile+Iron Tile, live exploration edit, and deletion/reference behavior.

## Invariants to preserve
- Starter examples are content, not special runtime branches.
