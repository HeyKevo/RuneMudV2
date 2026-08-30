# T-135 — Scenario J: limited-use Rune

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-134, T-118, T-066, T-027A
- **Architecture contracts:** RM-ARC-003, RM-ARC-005, RM-ARC-006
- **Requirements:** PA-RUNE-006, PA-RUNE-007, PA-EXEC-017

## Goal
Prove charge commitment, zero-charge behavior, Known State refresh, and lower-priority fallthrough.

## Scope
1. Equip a Rune Set with a charged limited-use Action Rune.
2. Trigger valid uses until charges reach zero.
3. Trigger again and observe Unavailable/fallthrough.
4. Verify a charge is consumed exactly once at Commit after target/prerequisites pass.
5. Verify missing target, failed prerequisite, pre-Commit cancellation/interruption, and duplicate-Commit attempt do not over-consume.
6. Verify a committed atomic action keeps the consumed charge even if its owning Weave is interrupted after completion.
7. Acquire more charges and verify one Known State refresh restores use.

## Acceptance criteria
- [ ] Each committed execution decrements once and count is visible.
- [ ] Missing target/prerequisite and pre-Commit termination consume nothing.
- [ ] Duplicate Commit cannot double-consume.
- [ ] Post-action activity interruption does not refund a committed charge.
- [ ] Zero charges keep the Weave saved, return Unavailable, and allow fallback.
- [ ] Replenishing charges refreshes Known State and restores eligibility.

## Verification
- Automated integration test plus client run; record actual results.

## Pass condition
Charges follow the shared Commit contract and never corrupt the saved Weave.
