# T-087 — Movement Stop hard-failure state

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-086, T-029, T-079
- **Architecture contracts:** RM-ARC-005, RM-ARC-007, RM-ARC-008
- **Requirements:** PA-EXEC-021, PA-EXEC-022, PA-EXEC-026, PA-UI-006

## Goal
Stop automation only when a declared hard movement objective fails, while preserving soft task-navigation fallthrough.

## Scope
- Consume an attempted movement ActionResult plus explicit severity.
- Enter Movement Stop only for failed required route transition, route-start return, or declared must-reach objective.
- Ensure a hard movement rule is actually submitted even when preflight predicts an absent/blocked exit, so `No North Exit` is observable.
- On Movement Stop, request full runtime Stop, show/trace the reason, and leave manual play available.
- Treat unreachable Node/chest/interaction navigation as soft by default and return to result fallthrough.

## Out of scope
- Movement action implementation (T-029).
- Route definition (T-086).

## Acceptance criteria
- [ ] Missing required route exit and unreachable route start enter Movement Stop.
- [ ] The missing direction/reason is displayed and traced.
- [ ] No lower-priority automatic action begins after the hard result.
- [ ] Unreachable mining/loot target does not enter Movement Stop unless explicitly declared must-reach.
- [ ] Manual control remains available after stop.

## Verification
- Tests: all hard cases, soft task navigation, explicit must-reach override, stop boundary, and player feedback.

## Invariants to preserve
- Hardness comes from movement intent, not the movement action category.
