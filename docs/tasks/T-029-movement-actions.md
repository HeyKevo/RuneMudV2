# T-029 — Movement actions: navigate and cardinal transition

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-015, T-016
- **Architecture contracts:** RM-ARC-006, RM-ARC-008
- **Requirements:** PA-CTRL-002, PA-CTRL-003, PA-TILE-007, PA-EXEC-021

## Goal
Expose movement through the shared action layer as two distinct capabilities: navigate within the current Tile, and transition through a cardinal exit.

## Scope
- Implement Move North, South, East, and West as actions resolving through T-016.
- Implement Navigate To Target, reaching legal action range through T-015.
- Return specific failure reasons: No North Exit, Exit Blocked, Target Unreachable, Target Lost.
- Carry an explicit movement intent and failure severity on the request or definition, using an extensible
  category set covering at minimum (RM-ARC-008):
  - route transition — hard;
  - route-start return — hard;
  - task navigation — soft;
  - optional navigation — soft;
  - explicit must-reach objective — hard, declared by the caller.
- Make hardness data or configuration supplied by the caller, never inferred from the fact that an action is
  a movement action.
- Default `Navigate To Target` to soft. Only an explicitly declared hard objective may escalate to Movement
  Stop later.

## Out of scope
- Route Focus behavior and the Movement Stop state itself (T-086, T-087); this task only classifies severity.
- Combat movement (T-050).

## Acceptance criteria
- [ ] Cardinal movement succeeds through a real exit and fails with No North Exit when absent.
- [ ] Navigate To Target reaches legal action range without caller-supplied coordinates.
- [ ] Failure reasons are specific and displayable.
- [ ] Every movement request carries an explicit intent and failure severity.
- [ ] `Navigate To Target` is soft by default and reports a soft failure when unreachable.
- [ ] A caller can mark a movement objective hard through data, and only such objectives are escalatable.
- [ ] No movement action is treated as hard merely because it is a movement action.
- [ ] Manual and automated movement requests resolve through the same code path.

## Verification
- Tests: successful transition, missing-exit reason, blocked-exit reason, navigation success, unreachable
  soft failure for `Navigate To Target`, explicit hard-objective classification, absence of blanket hard
  classification, and manual/automation parity.

## Invariants to preserve
- A Rune supplies intent, target, or direction; pathing determines legal physical movement.
- Not every navigation failure is a Movement Stop.
