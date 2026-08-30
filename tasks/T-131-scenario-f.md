# T-131 — Scenario F: observable soft task failure

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-130, T-083, T-030, T-081A, T-044A
- **Architecture contracts:** RM-ARC-003, RM-ARC-005, RM-ARC-006
- **Requirements:** PA-GATHER-003, PA-EXEC-016, PA-EXEC-017, PA-EXEC-022

## Goal
Prove eligible actions with mutable missing prerequisites return visible soft results and fall through without starvation.

## Scope
- Detect Iron with no Pickaxe and let the mining rule submit Gather.
- Verify the rule is not silently skipped by preflight; it returns Failed: No Pickaxe, displays/traces, changes nothing, is suppressed for the cycle, and lower-priority behavior runs.
- Return from the Routine/Reflex without a state change and confirm suppression remains.
- Equip the Pickaxe through UI; confirm one Known State boundary opens a new cycle and mining succeeds.
- In combat, submit Heal with insufficient Mana; verify Unavailable and lower-priority action.

## Acceptance criteria
- [ ] No Pickaxe is an attempted observable result, not an omitted rule.
- [ ] Node/output/charges remain unchanged.
- [ ] Lower-priority behavior proceeds in the same cycle.
- [ ] No-state-change Return cannot retrigger the failed rule that cycle.
- [ ] Equipment change refreshes Known State once and enables a later attempt.
- [ ] Insufficient Mana behaves equivalently as Unavailable.
- [ ] No soft result stops runtime or starves lower priorities.

## Verification
- Deterministic integration tests plus client run; record exact results.

## Pass condition
Both soft failures remain visible and useful while execution proceeds.
