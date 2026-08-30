# T-102 — Rune Set loadout manager

- **Phase:** 8 — Authoring UX
- **Depends on:** T-101, T-076, T-077, T-089A, T-091A
- **Architecture contracts:** RM-ARC-009, RM-ARC-013, RM-ARC-014, RM-ARC-022
- **Requirements:** PA-UX-011, PA-UX-012, PA-UX-013, PA-SET-003

## Goal
Give the player a complete Rune Set management screen with safe selection, deletion, Reaction mode, and automation start behavior.

## Scope
- Create, name, duplicate, select, and delete Rune Sets.
- Show starting Focus, Reflex priorities, Routines, capacity, validation/unavailability, and Reaction mode.
- Start automation with a selected valid Rune Set.
- Outside combat, selecting a different set while automation is active applies through T-091A's safe automatic restart and shows Pending Restart until active.
- During combat, queue the selection for after combat and show Queued Until Combat Ends.
- Block deletion while a Rune Set is selected, running, the source of an active combat snapshot, or queued. List every blocking reason and require the player to clear/change that state first.
- Allow deletion of an inactive, unselected, unqueued set without leaving dangling IDs.
- Reorder Reflex priorities and preserve stable references.

## Out of scope
- In-play HUD (T-103).
- Runtime routing/snapshot/edit mechanisms (T-089A/T-091/T-091A).
- Usability test (T-102A).

## Acceptance criteria
- [ ] All management operations work for eligible sets.
- [ ] Screen shows all required configuration and problem information.
- [ ] Reaction mode is clear and changeable.
- [ ] Outside-combat active selection changes through safe restart; combat changes queue.
- [ ] Selected, running, snapshot-source, and queued Rune Sets cannot be deleted and every reason is shown.
- [ ] Inactive deletion leaves no dangling selected/queued/reference ID.
- [ ] A valid set can start automation; invalid/over-capacity sets cannot.

## Verification
- Client run with several sets: change outside combat, queue during combat, exercise every deletion block and successful deletion, reorder, and start automation.

## Invariants to preserve
- Rune Set lifecycle can never leave an invalid selected or queued identity.
