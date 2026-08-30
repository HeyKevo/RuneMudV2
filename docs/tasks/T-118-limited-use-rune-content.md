# T-118 — Limited-use Rune content

- **Phase:** 11 — Representative content
- **Depends on:** T-117, T-066, T-096
- **Requirements:** PA-RUNE-005, PA-RUNE-006, PA-RUNE-007, PA-RUNE-004

## Goal
Author at least one charged Rune capability that proves the limited-use model end to end.

## Scope
- Author one limited-use Action Rune with a charge count and a way to obtain more charges.
- Author at least one Rune granted by a Skill or ability, and at least one universal Rune, to show multiple acquisition sources.
- Display remaining uses in the palette and in the Rune Set screen.
- Ensure a successful execution consumes a charge and a failed prerequisite does not.
- Ensure a Weave using it stays saved at zero charges, with the Rune marked unavailable at runtime.

## Out of scope
- Final Rune rarity, upgrade, and replenishment economy, which are deferred.

## Acceptance criteria
- [ ] A limited-use Rune exists with visible remaining uses.
- [ ] Successful uses decrement it; failed prerequisites do not.
- [ ] At zero charges the Weave remains saved and the Rune is unavailable at runtime.
- [ ] Obtaining more charges restores usability.
- [ ] At least two distinct acquisition sources are demonstrated.

## Verification
- Tests plus a client run: decrement on success, no decrement on failure, zero-charge behavior, restoration, and multiple sources.

## Invariants to preserve
- Model ownership, unlock, and charges separately from the structural definition.
