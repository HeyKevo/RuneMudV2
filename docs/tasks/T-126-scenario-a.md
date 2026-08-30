# T-126 — Scenario A: fully manual RPG play

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-125A, T-062, T-115, T-117, T-044A, T-044C
- **Architecture contracts:** RM-ARC-010, RM-ARC-012, RM-ARC-013, RM-ARC-019, RM-ARC-025
- **Requirements:** PA-CORE-002, PA-CTRL-001, PA-CTRL-002, PA-COMBAT-026

## Goal
Prove the representative game loop is playable manually with no Weave or Rune Set.

## Scope
Execute end to end:

1. Start with automation Off and no Rune Set selected.
2. Move through multiple Overworld Tiles.
3. Equip/carry a Pickaxe through player UI and mine an Iron Node manually.
4. Select a known hostile and invoke Engage through normal gameplay UI.
5. In combat, split movement around an Ability, spend AP, accept or decline a Manual Reaction, and End Turn.
6. Let non-player opponents take legal turns.
7. Defeat them and return to exploration.
8. Issue an ordinary command during an enemy turn; verify it is accepted as one pending intent, reserves nothing, and executes only after turn-start revalidation. Also replace and cancel a pending command once.
9. Submit a direct out-of-turn ActionRequest through a test seam and verify Turn Authority rejects it.
10. Leave the human turn idle beyond watchdog duration and verify it remains open.

## Acceptance criteria
- [ ] No Weave, Rune Set, or debug command is required.
- [ ] Manual Engage starts combat through the shared action path.
- [ ] Manual Reaction ownership defaults correctly with automation Off/no set.
- [ ] Split movement, AP, Ability, Reaction, and End Turn work.
- [ ] Enemy turns complete.
- [ ] Out-of-turn player input is accepted as replaceable/cancellable pending intent and executes only when legal.
- [ ] A direct out-of-turn ActionRequest remains rejected by authority.
- [ ] Human turn does not auto-expire.
- [ ] Exploration resumes after victory.

## Verification
- Automated integration coverage plus a full client run; record actual results.

## Pass condition
The scenario completes with no automation configuration.
