# T-114A — Seal influence preview UI

- **Phase:** 10 — Seals
- **Depends on:** T-114, T-111, T-041
- **Architecture contracts:** RM-ARC-018
- **Requirements:** PA-UI-019, PA-UI-020, PA-SEAL-005, PA-SEAL-006

## Goal
Show the player what they are staging and what it will bias, and let them back out with nothing changed.

## Scope
- Present staged resources and their reserved quantities, drawn from the reservation held by the creation
  draft, not from a consumed balance.
- Show each staged resource's predicted direction of influence in readable language, promising no exact
  layout or count.
- Reflect reservation feedback in the inventory view so reserved quantities are visibly unavailable but not
  spent.
- Support cancellation before commit, releasing the reservation and changing nothing.
- Present the flow as portal creation or magical attunement rather than a random-map configuration screen.

## Out of scope
- The draft and reservation model itself, owned by T-114.
- Commit, entry, and rollback (T-114B).
- Influence weighting internals (T-111).

## Acceptance criteria
- [ ] Staged resources and their reserved quantities are visible before commit.
- [ ] Each staged resource yields a readable predicted-influence description with no exact promise.
- [ ] Reserved quantities show as unavailable in inventory while remaining uncommitted.
- [ ] Cancelling releases the reservation and leaves inventory exactly as it began.
- [ ] The presentation reads as magical attunement, not a technical configuration panel.

## Verification
- Client run: stage Wood, read the predicted influence, confirm the reservation appears in inventory, cancel,
  and confirm the inventory is byte-for-byte unchanged. Tests for reservation display and release.

## Invariants to preserve
- Seals are magical portals and bindings, never presented as science-fiction simulations.
- Staging reserves; it never consumes.
