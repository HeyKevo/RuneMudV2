# T-135 — Scenario J: limited-use Rune

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-134, T-118, T-066
- **Requirements:** PA-RUNE-006, PA-RUNE-007, PA-EXEC-017

## Goal
Prove charge consumption, zero-charge behavior, and lower-priority fallback all work together.

## Scope
Execute and verify the scenario end to end:

1. Equip a Rune Set containing a charged limited-use Action Rune.
2. Trigger the action successfully until its uses reach zero.
3. Trigger its rule again.

Verify that successful uses reduce the count, failed prerequisites do not, the Weave remains saved at zero, and lower-priority behavior proceeds when the Rune is unavailable. Add an automated integration test.

## Acceptance criteria
- [ ] Each successful execution decrements the remaining uses, and the count is visible.
- [ ] A failed prerequisite or invalid target consumes nothing.
- [ ] At zero the Weave remains saved and the Rune reports Unavailable at runtime.
- [ ] A lower-priority rule proceeds while the Rune is unavailable.
- [ ] Obtaining more charges restores the behavior.

## Verification
- Automated integration test plus a client run. Record the exact result of each.

## Pass condition
Successful uses reduce the count, failed prerequisites do not, the Weave remains saved at zero, and lower-priority behavior may proceed when the Rune is unavailable.
