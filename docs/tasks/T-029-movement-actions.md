# T-029 — Movement actions: navigate and cardinal transition

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-015, T-016
- **Requirements:** PA-CTRL-002, PA-CTRL-003, PA-TILE-007, PA-EXEC-021

## Goal
Expose movement through the shared action layer as two distinct capabilities: navigate within the current Tile, and transition through a cardinal exit.

## Scope
- Implement Move North, South, East, and West as actions resolving through T-016.
- Implement Navigate To Target, reaching legal action range through T-015.
- Return specific failure reasons: No North Exit, Exit Blocked, Target Unreachable, Target Lost.
- Classify a failed required route transition so the runtime can later escalate it to Movement Stop, while leaving ordinary navigation failures soft.

## Out of scope
- Route Focus behavior and Movement Stop escalation (T-086, T-087).
- Combat movement (T-050).

## Acceptance criteria
- [ ] Cardinal movement succeeds through a real exit and fails with No North Exit when absent.
- [ ] Navigate To Target reaches legal action range without caller-supplied coordinates.
- [ ] Failure reasons are specific and displayable.
- [ ] Manual and automated movement requests resolve through the same code path.

## Verification
- Tests: successful transition, missing-exit reason, blocked-exit reason, navigation success and unreachable failure, manual/automation parity.

## Invariants to preserve
- A Rune supplies intent, target, or direction; pathing determines legal physical movement.
