# T-128 — Scenario C: full automated route

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-127, T-086, T-119
- **Requirements:** PA-EXEC-003, PA-EXEC-009, PA-KNOW-004, PA-EXEC-022

## Goal
Prove the full automation loop runs without player input and without persistent Rune memory.

## Scope
Execute and verify the scenario end to end:

1. Equip a Rune Set containing the Mining Route Focus and the required Reflexes and Routines.
2. Start automation at the route start.
3. The Character follows the cardinal route.
4. Each entered Tile is rescanned from current Known State.
5. Hostiles trigger combat.
6. Iron triggers mining.
7. Ordinary failures display and continue.
8. The route repeats until the Character is defeated or the player stops automation.

Add an automated integration test running several full route cycles.

## Acceptance criteria
- [ ] The loop runs unattended across multiple route cycles.
- [ ] Every Tile entry rescans current state rather than reusing prior knowledge.
- [ ] Combat and mining both trigger from Reflexes during the route.
- [ ] An ordinary failure displays and the loop continues.

## Verification
- Automated integration test over multiple cycles plus a client run. Record the exact result of each.

## Pass condition
The loop proceeds without player input and without relying on persistent Rune memory.
