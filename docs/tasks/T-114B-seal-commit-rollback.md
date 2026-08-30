# T-114B — Seal creation commit, entry, and rollback

- **Phase:** 10 — Seals
- **Depends on:** T-114A, T-109B, T-112
- **Architecture contracts:** RM-ARC-018
- **Requirements:** PA-SEAL-001, PA-SEAL-006, PA-SEAL-008, PA-SEAL-009, PA-UI-021

## Goal
Make Seal creation an all-or-nothing transaction: either a Seal exists and the resources were spent exactly
once, or nothing happened at all.

## Scope
- Commit the creation draft atomically: consume the staged reservation exactly once under the pre-alpha
  `ConsumeOnSuccessfulCreation` policy.
- Record the exact committed resource set as part of the generation identity and influence inputs.
- Run generation and its T-109B validation as part of the transaction.
- Roll back completely on generation or persistence failure: restore resources, create no active Seal, and
  report the failure to the player.
- Make retry safe: neither double-consuming nor double-refunding.
- Create the active Seal and let the player enter it, forcing no Roam, Shroud clearing, or other automated
  phase on entry.
- Trace staging, commit, generation outcome, rollback, and entry.

## Out of scope
- Staging presentation and cancellation (T-114A).
- Generation internals (T-109, T-109A, T-109B) and population (T-113).
- Final Seal lifetime, collapse, and repopulation rules, which are deferred.

## Acceptance criteria
- [ ] A successful creation consumes the staged resources exactly once.
- [ ] The committed resource set is stored in the generation identity and influence inputs.
- [ ] A forced generation failure rolls back fully: resources restored, no active Seal, failure reported.
- [ ] Retrying after a failure neither double-consumes nor double-refunds.
- [ ] The player can enter the created Seal, with no automated phase forced on entry.
- [ ] The consumption policy is replaceable without changing the transaction structure.

## Verification
- Tests: exactly-once consumption, identity capture of the committed set, forced-failure rollback, retry
  safety, and policy replaceability. Client run: create and enter a Seal, and confirm no automated phase
  begins.

## Invariants to preserve
- Entering a Seal must not force any automated phase.
- The consumption policy is a replaceable pre-alpha contract, not a final product rule.
