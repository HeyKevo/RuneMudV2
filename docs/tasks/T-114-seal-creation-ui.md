# T-114 — Seal creation interface

- **Phase:** 10 — Seals
- **Depends on:** T-113, T-111, T-041
- **Requirements:** PA-UI-019, PA-UI-020, PA-UI-021, PA-SEAL-006, PA-SEAL-009

## Goal
Let the player stage resources, see their predicted influence, create a Seal, and enter it, presented as magical attunement rather than a settings panel.

## Scope
- Provide an in-world or menu-based Seal creator where the player stages resources from inventory.
- Show each staged resource's predicted direction of influence before creation.
- Create the Seal and allow the player to enter it.
- Allow cancellation before final creation with all staged resources returned.
- Present the flow as portal creation or magical attunement, not a random-map configuration screen.
- Impose no forced automated phase on entry.

## Out of scope
- Generation internals (T-109 to T-113).

## Acceptance criteria
- [ ] Resources can be staged from inventory and the predicted influence is shown.
- [ ] Creating the Seal produces a Map matching the staged influence, and the player can enter it.
- [ ] Cancelling before creation returns all staged resources.
- [ ] Entering the Seal forces no Roam, Shroud clearing, or other automated phase.
- [ ] The presentation reads as magical rather than technical.

## Verification
- Run the client, stage Wood, read the predicted influence, cancel and confirm resources are returned, then create and enter the Seal.

## Invariants to preserve
- Entering a Seal must not force any automated phase; the player may begin manually or with any valid Rune Set.
