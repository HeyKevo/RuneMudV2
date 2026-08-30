# T-033 — Manual input routed through the action layer

- **Phase:** 3 — Shared action layer
- **Depends on:** T-032A, T-027B
- **Architecture contracts:** RM-ARC-006, RM-ARC-007
- **Requirements:** PA-CTRL-001, PA-CTRL-002, PA-CTRL-003, PA-CORE-002

## Goal
Give the player direct manual control while routing every command through the same action and control-claim systems automation uses.

## Scope
- Implement input for continuous movement, cardinal transitions, nearby interaction, gathering, opening/looting, Item use, equipment, and Engage.
- Route every command through the shared action pipeline with source Manual.
- Consume target context through a read-only `ManualTargetContextProvider`, or equivalent, that accepts only Character-known candidates. Use a test adapter in this task; T-044C later binds the shipped selection UI to the same seam.
- Declare required control claims for every manual command so T-092 can compare them with active automated claims.
- Keep all exploration gameplay viable without a Weave or Rune Set.

## Out of scope
- Manual combat turns (T-062).
- Player-facing selection/cycling and Engage button presentation (T-044C), which later supplies the production target provider.
- Inventory/equipment screens (T-044A).
- Running-automation takeover behavior (T-092).

## Acceptance criteria
- [ ] The player can move, transition, gather, interact, loot, use/equip Items, and request Engage with no Weave configured.
- [ ] No manual command bypasses shared validation or lifecycle.
- [ ] Targeted commands accept only target context supplied through the Character-known target-provider seam.
- [ ] Every manual command declares the correct control claims.

## Verification
- Tests plus client run covering each capability and confirming shared-pipeline traces.

## Invariants to preserve
- Manual play is always viable without automation.
