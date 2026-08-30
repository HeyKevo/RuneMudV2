# T-114 — Seal creation interface

- **Phase:** 10 — Seals
- **Depends on:** T-113, T-111, T-041
- **Architecture contracts:** RM-ARC-018
- **Requirements:** PA-UI-019, PA-UI-020, PA-UI-021, PA-SEAL-006, PA-SEAL-009

## Goal
Own the Seal creation transaction model: a draft that reserves staged resources without consuming them, and
cancels cleanly. Preview presentation is owned by T-114A and commit, entry, and rollback by T-114B.

## Scope
- Define a `SealCreationDraft`, or equivalent transaction model, holding the staged resource set and its
  reservation state.
- Reserve staged inventory quantities without consuming them. A reserved quantity is unavailable for other
  use but is not spent (RM-ARC-018).
- Support cancellation before commit: release the reservation and change nothing.
- Expose the staged set as the influence input the generation identity will capture at commit.
- Keep the consumption policy replaceable, using `ConsumeOnSuccessfulCreation` as the pre-alpha default.
- Provide the in-world or menu entry point through which the player opens the creator.

## Out of scope
- Staged-resource presentation and predicted influence display (T-114A).
- Commit, consumption, generation failure rollback, active Seal creation, and entry (T-114B).
- Generation internals (T-109 to T-113).

## Acceptance criteria
- [ ] Staging reserves inventory quantities without consuming them.
- [ ] A reserved quantity is unavailable for other use while remaining unspent.
- [ ] Cancelling before commit releases the reservation and leaves inventory exactly as it began.
- [ ] The staged set is exposed as the influence input for identity capture at commit.
- [ ] The consumption policy is replaceable without changing the draft model.
- [ ] No resource is consumed anywhere in this task.

## Verification
- Tests: reservation without consumption, unavailability of reserved quantities, cancellation restoring the
  exact starting inventory, influence-input exposure, and policy replaceability. Client run: open the creator
  and stage Wood.

## Invariants to preserve
- Staging reserves; it never consumes.
- The consumption policy is a replaceable pre-alpha contract, not a final product rule.
