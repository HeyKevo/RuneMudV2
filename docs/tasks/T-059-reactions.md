# T-059 — Reactions as first-class combat events

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-057A, T-047A
- **Architecture contracts:** RM-ARC-010, RM-ARC-011
- **Requirements:** PA-COMBAT-023, PA-COMBAT-024, PA-COMBAT-025

## Goal
Model Reactions as first-class combat opportunities that can occur outside the reacting combatant's normal turn.

## Scope
- Define a reaction as content declaring its trigger, legal target, resource or availability limit, and result.
- Implement a trigger and opportunity system that raises reaction opportunities at valid moments, independent of any single ability's code.
- Issue each opportunity as a reaction-authority token from T-047A, carrying its trigger, eligible reactor,
  legal targets, and expiration rule. A Reaction executes only against a live token (RM-ARC-010).
- Route the opportunity according to the Rune Set's Reaction ownership policy, so exactly one of the manual
  prompt or automatic selection owns it. The policy model is owned by T-089A.
- Resolve reaction effects through the generic effect model in T-057A.
- Enforce eligibility: a reaction must not execute when its requirements are unmet.
- Consume whatever provisional resource the implementation defines, only on genuine execution.
- Support both a manual prompt and automated selection, resolving through the same rules.

## Out of scope
- The manual reaction prompt UI (T-061B) and automated reaction selection logic (T-090).
- The Reaction ownership policy model itself (T-089A).
- Final reaction economy.

## Acceptance criteria
- [ ] A reaction can trigger outside the reacting combatant's turn.
- [ ] An ineligible reaction never executes.
- [ ] A Reaction without a live opportunity token is rejected, including when the request is constructed directly.
- [ ] An expired opportunity token cannot be redeemed.
- [ ] An opportunity is owned by exactly one of the manual prompt or automatic selection, never both.
- [ ] Reactions are content, not exceptions embedded inside individual abilities.
- [ ] Manual and automated reaction resolution use the same rules.

## Verification
- Tests: out-of-turn trigger, ineligibility rejection, missing and expired token rejection, single-owner
  routing, resource consumption on execution only, and manual/automation parity.

## Invariants to preserve
- Reactions are first-class combat opportunities, not ad hoc exceptions inside abilities.
