# T-089 — Combat automation turn driver

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-088, T-085, T-062, T-056, T-047A, T-081A
- **Architecture contracts:** RM-ARC-005, RM-ARC-007, RM-ARC-010, RM-ARC-021
- **Requirements:** PA-EXEC-004, PA-COMBAT-026, PA-COMBAT-027, PA-COMBAT-028, PA-COMBAT-029

## Goal
Let automation take the Character's combat turn, choosing from exactly the same legal options a manual player has.

## Scope
- Activate or continue the current uninterrupted Combat Routine under RM-ARC-021 at the start of the Character's turn and after each resolved movement or action, until it returns, ends the turn, is interrupted, or exhausts legal options.
- Draw the legal option set from the same source the manual UI uses.
- Validate current-turn authority for every ordinary combat action it requests. Automation must not bypass the
  authority check merely because it holds direct access to the action service (RM-ARC-010).
- Declare the Combat Action and Movement control claims of the action it is executing or has pending, so
  manual takeover conflict detection can see them (RM-ARC-007).
- Apply decision-cycle suppression within a turn: an action that returns a soft result with no state change is
  not immediately reselected in the same cycle (RM-ARC-005).
- Support the required tactical decisions: use a self-centered multi-target ability when enough known hostiles are adjacent; use a patterned ability when enough known hostiles fit the pattern; move toward a legal attack position when a known hostile is out of range; attack when one is in range; end the turn when no useful action remains.
- Re-evaluate remaining Action Points and Movement Allowance after each resolution.
- Trace each turn decision with the rule, values, action, and result.

## Out of scope
- Automated Reactions (T-090) and the Reaction ownership policy (T-089A).
- The non-player enemy turn driver (T-060A), which is a different controller.

## Acceptance criteria
- [ ] Automation evaluates/continues at turn start and after each resolved movement or action without restarting an uninterrupted multi-step Routine at its entry.
- [ ] The automated option set matches the manual option set for the same state.
- [ ] All five listed tactical decisions are expressible and executable.
- [ ] Automation ends the turn when no useful action remains.
- [ ] An automated ordinary action attempted outside the Character's turn is rejected by turn authority.
- [ ] A soft-failing action is not reselected within the same decision cycle.
- [ ] The active and pending automated combat action expose their control claims.

## Verification
- Tests: activation/continuation cadence, uninterrupted multi-step Routine progression, option-set parity with manual, each tactical decision on a fixed layout, and turn end on exhaustion.

## Invariants to preserve
- Manual and automated turns use the same legal action evaluation.
