# T-126 — Scenario A: fully manual RPG play

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-125A, T-062, T-115, T-117, T-044A, T-044C
- **Architecture contracts:** RM-ARC-012, RM-ARC-019
- **Requirements:** PA-CORE-002, PA-CTRL-001, PA-CTRL-002, PA-COMBAT-014

## Goal
Prove the whole game is playable manually with automation off and no Weave configured.

## Scope
Execute and verify the scenario end to end:

1. Start with automation Off.
2. Move through multiple Overworld Tiles manually.
3. Enter a Tile with an Iron Node.
4. Equip the Pickaxe through the player-facing inventory UI, mine manually, then unequip it through the same
   UI and confirm the next mining attempt reports No Pickaxe.
5. Enter a Tile holding several known interactables and select among them through the player-facing target
   selection control.
6. Enter combat manually.
7. Move, spend Action Points, split movement around an action, use an ability, use or decline a Reaction, and end the turn.
8. Take an extended pause during the human turn and confirm no no-progress watchdog ends it.
9. Let non-player combatants take and end their own turns through the shared action layer.
10. Defeat the enemies and return to exploration.

Add an automated integration test for every step that can run without rendering, and record what required a client run.

## Acceptance criteria
- [ ] Every step completes with no Rune Weave configured and without any debug command.
- [ ] The Pickaxe is equipped and unequipped through player-facing UI, and its state affects mining.
- [ ] Multiple known interactables in one Tile can be selected among through player-facing UI.
- [ ] Non-player combatants take legal turns and end them; the encounter never stalls on their turn.
- [ ] An extended human-turn pause is never ended by no-progress protection.
- [ ] Split movement around an action works within one turn.
- [ ] A Reaction can be both used and declined.
- [ ] Combat concludes and exploration resumes.

## Verification
- Automated integration test for the simulation-side steps, plus a client run of the full scenario. Record the exact result of each.

## Pass condition
No Rune Weave is required to complete the scenario.
