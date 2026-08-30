# T-089 — Combat automation turn driver

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-088, T-062, T-056
- **Requirements:** PA-EXEC-004, PA-COMBAT-026, PA-COMBAT-027, PA-COMBAT-028, PA-COMBAT-029

## Goal
Let automation take the Character's combat turn, choosing from exactly the same legal options a manual player has.

## Scope
- Evaluate the active combat behavior at the start of the Character's turn and again after each resolved movement or action, until it ends the turn or exhausts legal options.
- Draw the legal option set from the same source the manual UI uses.
- Support the required tactical decisions: use a self-centered multi-target ability when enough known hostiles are adjacent; use a patterned ability when enough known hostiles fit the pattern; move toward a legal attack position when a known hostile is out of range; attack when one is in range; end the turn when no useful action remains.
- Re-evaluate remaining Action Points and Movement Allowance after each resolution.
- Trace each turn decision with the rule, values, action, and result.

## Out of scope
- Automated Reactions (T-090).

## Acceptance criteria
- [ ] Automation evaluates at turn start and after each resolved movement or action.
- [ ] The automated option set matches the manual option set for the same state.
- [ ] All five listed tactical decisions are expressible and executable.
- [ ] Automation ends the turn when no useful action remains.

## Verification
- Tests: evaluation cadence, option-set parity with manual, each tactical decision on a fixed layout, and turn end on exhaustion.

## Invariants to preserve
- Manual and automated turns use the same legal action evaluation.
