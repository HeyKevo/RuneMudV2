# T-041 — Main HUD: character status and Tile identity

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-035, T-018, T-008
- **Requirements:** PA-UI-001, PA-UI-002, PA-UI-003

## Goal
Show the player the character status and location context needed for both manual and automated decisions, without turning the game view into a console.

## Scope
- Display current health and every pre-alpha resource used by decisions, including the resource consumed by Heal and Forked Lightning.
- Display the current Tile name or identity and the current Map/Area or Seal.
- Keep the world and Character the primary visual focus.
- Drive every value from simulation state with no duplicated HUD-side copy.

## Out of scope
- Automation status (T-103) and combat UI (T-061).

## Acceptance criteria
- [ ] Health and the relevant resources are visible and update from simulation state.
- [ ] The current Tile and current Map or Seal are visible.
- [ ] The HUD does not obscure the world view.

## Verification
- Run the client, move between Tiles and Maps, and confirm the HUD updates.

## Invariants to preserve
- Automation information supports play rather than replacing the game view with a programming console.
