# T-047A — Combat turn and Reaction authority

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-047
- **Architecture contracts:** RM-ARC-010, RM-ARC-019
- **Requirements:** PA-COMBAT-009, PA-COMBAT-012, PA-COMBAT-017, PA-COMBAT-023, PA-COMBAT-026

## Goal
Make the encounter the sole authority over ordinary turns and Reaction opportunities.

## Scope
- Own exactly one current actor at a time.
- Issue turn authority proving encounter, actor, phase, AP, and Movement Allowance legality.
- Require every ordinary combat action to validate authority before Commit.
- Issue Reaction opportunity authority as the sole exception.
- Reject directly submitted out-of-turn ordinary `ActionRequest` objects from manual, AI, and automation sources identically with `Unavailable: Not Your Turn`.
- Expose the turn-start boundary consumed by T-047B. The player command layer may hold a deferred intent, but Turn Authority never queues or executes it early.
- Keep Stop Automation available during every turn.
- Apply no-progress protection only to automated/non-player turns, never human turns or manual Reaction decisions.
- Trace grants, validation, rejection, and expiry.

## Out of scope
- Reaction content/opportunity raising (T-059).
- Deferred player command intent (T-047B).
- Reaction routing policy (T-059A/T-089A).
- Turn resource amounts (T-049).

## Acceptance criteria
- [ ] Only the current actor may execute an ordinary combat action.
- [ ] Directly constructed out-of-turn requests from all caller types return the same authority reason.
- [ ] A directly submitted out-of-turn manual ActionRequest is rejected; no authority-layer queue exists.
- [ ] Reactions require a live opportunity token and fail after expiry.
- [ ] Stop Automation is available off-turn.
- [ ] Human turns and manual Reaction decisions never auto-expire through no-progress protection.

## Verification
- Tests: direct ActionRequest authority enforcement for all sources, turn-start boundary publication, expired Reaction rejection, Stop availability, and human idle survival.

## Invariants to preserve
- Full manual control remains subject to turn-based legality.
