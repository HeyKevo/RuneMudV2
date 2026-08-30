# T-102 — Rune Set loadout manager

- **Phase:** 8 — Authoring UX
- **Depends on:** T-101, T-076, T-077
- **Requirements:** PA-UX-011, PA-UX-012, PA-UX-013, PA-SET-003

## Goal
Give the player a screen for managing Rune Sets and starting automation without touching any debug interface.

## Scope
- Support creating, naming, duplicating, selecting, and deleting Rune Sets.
- Show the starting Focus, enabled Reflexes with their priority order, referenced Routines, capacity usage against the limit, and any invalid or unavailable components.
- Allow reordering Reflex priority from this screen.
- Provide the control to select a valid Rune Set and start automation.
- Block starting an invalid or over-capacity Rune Set, with the specific reason.

## Out of scope
- The in-play automation HUD (T-103).

## Acceptance criteria
- [ ] All five Rune Set management operations are available.
- [ ] The screen shows starting Focus, Reflexes with priority, Routines, capacity usage, and problems.
- [ ] Reflex priority can be reordered and the change takes effect.
- [ ] Automation can be started from here without a debug interface.
- [ ] An invalid or over-capacity set cannot be started, and the reason is shown.

## Verification
- Run the client, build two Rune Sets including an over-capacity one, reorder priorities, and start automation from the screen.

## Invariants to preserve
- The player must be able to select a valid Rune Set and start automation without entering a development or debug interface.
