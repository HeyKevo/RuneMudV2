# T-089A — Rune Set Reaction control integration

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-089, T-076, T-059A
- **Architecture contracts:** RM-ARC-013, RM-ARC-014
- **Requirements:** PA-COMBAT-023, PA-COMBAT-025, PA-SET-001, PA-CTRL-007, PA-UI-017

## Goal
Bind Rune Set configuration and combat snapshots to the Reaction routing policy already defined by T-059A.

## Scope
- Read Reaction mode from the active Rune Set outside combat and from the combat snapshot during combat.
- Supply that effective mode to T-059A; do not duplicate routing logic.
- Under Manual mode, prevent automated selection and let the prompt path own the opportunity.
- Under Automatic mode, expose the opportunity to eligible Reaction Reflex evaluation and clean decline.
- Keep manual default behavior when automation is Off/no valid set exists.
- Expose mode/status for T-102/T-103 and persistence of saved Rune Set configuration in T-122.
- Trace configured mode, effective source, and routing outcome.

## Out of scope
- Opportunity creation/routing defaults (T-059/T-059A).
- Automatic Reaction execution details (T-090).
- UI rendering (T-061B/T-102).

## Acceptance criteria
- [ ] Active Rune Set mode controls routing outside combat.
- [ ] Combat uses the frozen snapshot mode.
- [ ] Automation Off/no set remains Manual.
- [ ] Manual and Automatic paths never both receive one opportunity.
- [ ] A future Reaction mode can be added without redesigning Rune Set references or the router.
- [ ] Effective source/mode is traced.

## Verification
- Tests: selected-set mode, snapshot mode, no-set default, mutual exclusion, extensibility, and traces.

## Invariants to preserve
- T-059A is the sole opportunity router.
