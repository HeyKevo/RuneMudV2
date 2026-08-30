# T-112 — Entrance Tile and return portal

- **Phase:** 10 — Seals
- **Depends on:** T-109B, T-016
- **Architecture contracts:** RM-ARC-017, RM-ARC-024
- **Requirements:** PA-SEAL-008, PA-SEAL-001, PA-COMBAT-007

## Goal
Guarantee every validated Seal graph has one reachable Entrance Tile and a special return portal to the Overworld.

## Scope
- Ensure exactly one Entrance Tile contains the portal/return interaction.
- Return to the recorded Overworld departure location through the special-transition seam.
- Block use while combat is active with a specific reason.
- Present it as a magical portal.
- Consume T-109B's reachability result rather than reimplementing generation validation.

## Out of scope
- Seal lifetime/collapse/repopulation.

## Acceptance criteria
- [ ] Every validated Seal has exactly one Entrance and return portal.
- [ ] Return places the Character at the correct Overworld location.
- [ ] Combat blocks return with a reason.
- [ ] Entrance reachability is inherited from and verified by T-109B.
- [ ] Portal does not consume a false cardinal exit.

## Verification
- Tests across seeds: uniqueness, reachability contract, return placement, combat block, and special-transition identity.

## Invariants to preserve
- Seals are magical realms, not simulations.
