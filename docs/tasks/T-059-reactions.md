# T-059 — Reactions as first-class combat events

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-057
- **Requirements:** PA-COMBAT-023, PA-COMBAT-024, PA-COMBAT-025

## Goal
Model Reactions as first-class combat opportunities that can occur outside the reacting combatant's normal turn.

## Scope
- Define a reaction as content declaring its trigger, legal target, resource or availability limit, and result.
- Implement a trigger and opportunity system that raises reaction opportunities at valid moments, independent of any single ability's code.
- Enforce eligibility: a reaction must not execute when its requirements are unmet.
- Consume whatever provisional resource the implementation defines, only on genuine execution.
- Support both a manual prompt and automated selection, resolving through the same rules.

## Out of scope
- The reaction prompt UI (T-061) and automated reaction selection logic (T-090).
- Final reaction economy.

## Acceptance criteria
- [ ] A reaction can trigger outside the reacting combatant's turn.
- [ ] An ineligible reaction never executes.
- [ ] Reactions are content, not exceptions embedded inside individual abilities.
- [ ] Manual and automated reaction resolution use the same rules.

## Verification
- Tests: out-of-turn trigger, ineligibility rejection, resource consumption on execution only, and manual/automation parity.

## Invariants to preserve
- Reactions are first-class combat opportunities, not ad hoc exceptions inside abilities.
