# T-029 — Movement actions: navigation and cardinal transition

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-015, T-016
- **Architecture contracts:** RM-ARC-005, RM-ARC-006, RM-ARC-008
- **Requirements:** PA-CTRL-002, PA-CTRL-003, PA-TILE-007, PA-EXEC-021

## Goal
Expose movement through the shared action layer as intra-Tile navigation and cardinal Tile transition with explicit failure severity.

## Scope
- Implement Move North, South, East, and West through T-016.
- Implement Navigate To Target through T-015, reaching legal action range without caller-supplied coordinates.
- Return specific results: No Direction Exit, Exit Blocked, Target Unreachable, and Target Lost.
- Carry movement intent/failure severity covering route transition, route-start return, task navigation, optional navigation, and explicit must-reach objective.
- Make route transition and route-start return hard; task and optional navigation soft; allow a caller to mark an explicit must-reach objective hard.
- Do not prefilter a required cardinal route step merely because the current direction is absent or unknown. Submit it so the action can produce the observable failure consumed by Movement Stop.
- Default Navigate To Target to soft.

## Out of scope
- Route Focus behavior and Movement Stop state (T-086, T-087).
- Combat movement (T-050).

## Acceptance criteria
- [ ] Cardinal transition succeeds through a real exit.
- [ ] A required North route step with no North exit returns Failed: No North Exit rather than being silently skipped.
- [ ] Navigate To Target reaches legal range without coordinates.
- [ ] Unreachable task navigation returns a soft Target Unreachable result.
- [ ] Every request carries explicit intent/severity and no movement is hard merely because it is movement.
- [ ] Manual and automated requests use the same code path.

## Verification
- Tests: successful transition, missing/blocked exit, uncertain direction attempted at runtime, navigation success, soft unreachable target, explicit hard objective, and caller parity.

## Invariants to preserve
- Runes state intent; navigation determines legal physical movement.
