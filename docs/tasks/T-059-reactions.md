# T-059 — Reactions as first-class combat opportunities

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-057A, T-047A
- **Architecture contracts:** RM-ARC-006, RM-ARC-010, RM-ARC-011
- **Requirements:** PA-COMBAT-023, PA-COMBAT-024, PA-COMBAT-025

## Goal
Model Reactions as first-class, authority-bound combat opportunities independent of any specific Ability or controller.

## Scope
- Define Reaction content declaring trigger, legal reactor/target, resource or availability limit, and generic effects.
- Raise a reaction-opportunity token at valid moments through the encounter, carrying trigger, reactor, legal targets, and expiration.
- Require a live token for execution and reject missing, reused, or expired tokens.
- Resolve effects through T-057A and costs through the shared action lifecycle.
- Publish each opportunity once to the routing service implemented by T-059A.
- Enforce eligibility and consume resources only at Commit.
- Keep manual and automated execution on the same Reaction action path.

## Out of scope
- Choosing Manual versus Automatic ownership (T-059A/T-089A).
- Manual prompt UI (T-061B).
- Automatic Reflex selection (T-090).
- Final Reaction economy.

## Acceptance criteria
- [ ] A Reaction can execute outside the reactor's normal turn.
- [ ] Missing, reused, and expired opportunity tokens are rejected.
- [ ] Ineligible Reactions do not Commit or consume resources.
- [ ] An opportunity is published exactly once to the routing service.
- [ ] Reaction definitions are content, not Ability-specific exceptions.
- [ ] Manual and automated execution resolve identically.

## Verification
- Tests: out-of-turn trigger, token validation/one-use behavior, ineligibility, resource Commit, one routing publication, and caller parity.

## Invariants to preserve
- A Reaction opportunity can resolve at most once.
