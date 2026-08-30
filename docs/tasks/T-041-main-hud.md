# T-041 — Main HUD: character status and Tile identity

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-035, T-018, T-008
- **Requirements:** PA-UI-001, PA-UI-002, PA-UI-003

## Goal
Show the player the character status and location context needed for both manual and automated decisions, without turning the game view into a console.

## Scope
- Display current health and the registered Character resources marked HUD-visible. Use representative fixture resources in this task; later Ability content binds Heal and Forked Lightning to those same resource definitions without changing the HUD.
- Display the current Tile name or identity and the current Map/Area or Seal.
- Keep the world and Character the primary visual focus.
- Drive every value from simulation state with no duplicated HUD-side copy.

## Out of scope
- Automation status (T-103) and combat UI (T-061).

## Acceptance criteria
- [ ] Health and every registered HUD-visible representative resource are visible and update from simulation state.
- [ ] Registering another HUD-visible resource requires no screen-specific code branch.
- [ ] The current Tile and current Map or Seal are visible.
- [ ] The HUD does not obscure the world view.

## Verification
- Run the client, mutate fixture resources, move between Tiles and Maps, and confirm the HUD updates. Add a registry-driven resource test.

## Invariants to preserve
- Automation information supports play rather than replacing the game view with a programming console.
