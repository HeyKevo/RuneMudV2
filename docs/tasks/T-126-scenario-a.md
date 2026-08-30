# T-126 — Scenario A: fully manual RPG play

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-125, T-062, T-115, T-117
- **Requirements:** PA-CORE-002, PA-CTRL-001, PA-CTRL-002, PA-COMBAT-014

## Goal
Prove the whole game is playable manually with automation off and no Weave configured.

## Scope
Execute and verify the scenario end to end:

1. Start with automation Off.
2. Move through multiple Overworld Tiles manually.
3. Enter a Tile with an Iron Node.
4. Equip or carry a Pickaxe and mine manually.
5. Enter combat manually.
6. Move, spend Action Points, split movement around an action, use an ability, use or decline a Reaction, and end the turn.
7. Defeat the enemies and return to exploration.

Add an automated integration test for every step that can run without rendering, and record what required a client run.

## Acceptance criteria
- [ ] Every step completes with no Rune Weave configured.
- [ ] Split movement around an action works within one turn.
- [ ] A Reaction can be both used and declined.
- [ ] Combat concludes and exploration resumes.

## Verification
- Automated integration test for the simulation-side steps, plus a client run of the full scenario. Record the exact result of each.

## Pass condition
No Rune Weave is required to complete the scenario.
