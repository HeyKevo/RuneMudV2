# T-112 — Entrance Tile and return portal

- **Phase:** 10 — Seals
- **Depends on:** T-109, T-016
- **Requirements:** PA-SEAL-008, PA-SEAL-001, PA-COMBAT-007

## Goal
Guarantee every generated Seal has an Entrance Tile with a working return point to the Overworld.

## Scope
- Ensure generation always produces exactly one Entrance Tile containing a portal or equivalent return point.
- Implement the return transition back to the Overworld location the Character departed from.
- Block the return while combat is active, with a specific reason.
- Present the entrance and return as magical portals, not technical transitions.

## Out of scope
- Seal lifetime, collapse, and repopulation, which are deferred.

## Acceptance criteria
- [ ] Every generated Seal contains exactly one Entrance Tile with a return point.
- [ ] Returning places the Character back at the correct Overworld location.
- [ ] Returning during combat is blocked with a specific reason.
- [ ] The Entrance is reachable from every generated Tile.

## Verification
- Tests: entrance presence and uniqueness across many seeds, return placement, combat block, and reachability.

## Invariants to preserve
- Seals are magical portals and realms, never science-fiction simulations or virtual spaces.
