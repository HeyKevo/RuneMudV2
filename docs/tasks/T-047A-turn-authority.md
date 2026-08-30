# T-047A — Combat turn and Reaction authority

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-047
- **Architecture contracts:** RM-ARC-010, RM-ARC-019
- **Requirements:** PA-COMBAT-009, PA-COMBAT-012, PA-COMBAT-017, PA-COMBAT-023, PA-COMBAT-026

## Goal
Make the encounter the sole authority over who may act. Every ordinary combat action must prove it belongs
to the current actor, whatever submitted it.

## Scope
- Make the encounter own exactly one authoritative current actor at a time.
- Issue a turn-authority token, or equivalent proof, validating that the encounter is active, the
  requesting Entity is the current actor, the action is legal in the current phase, and required Action
  Points and Movement Allowance remain.
- Require every ordinary combat action to validate that authority before the action pipeline commits.
- Issue reaction-opportunity tokens as the single pre-alpha exception, each carrying its trigger, eligible
  reactor, legal targets, and expiration rule.
- Reject an out-of-turn ordinary action identically for manual input, non-player AI, and Rune automation,
  with a distinct authority-rejection reason.
- Establish that no-progress protection may end an automated or non-player turn but never force-ends a
  manually controlled human turn (RM-ARC-019).
- Trace every authority grant, validation, rejection, and token expiry.

## Out of scope
- Reaction content and opportunity raising (T-059).
- Reaction ownership policy (T-089A) and the manual prompt (T-061B).
- Turn resources themselves (T-049).

## Acceptance criteria
- [ ] Only the current actor can perform an ordinary combat action.
- [ ] A directly constructed action request from a non-current actor is rejected with an authority reason.
- [ ] Manual, AI, and automation callers are rejected by the same check, with no privileged path.
- [ ] A Reaction validates a live opportunity token and is refused once the token expires.
- [ ] Stop Automation remains available during another combatant's turn.
- [ ] No-progress protection cannot end a manually controlled human turn.

## Verification
- Tests: current-actor enforcement, out-of-turn rejection for all three caller kinds, expired reaction token
  refusal, Stop Automation availability off-turn, and a human turn surviving an idle no-progress window.

## Invariants to preserve
- Manual input, enemy AI, and Rune automation submit actions through the same authority checks.
- Initiative is fixed for the encounter and exists independently of participation.
