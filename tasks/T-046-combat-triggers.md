# T-046 — Combat triggers and participant activation

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-045, T-019, T-020A, T-027A, T-032A
- **Architecture contracts:** RM-ARC-004, RM-ARC-006
- **Requirements:** PA-COMBAT-003, PA-COMBAT-004, PA-COMBAT-005, PA-COMBAT-006, PA-COMBAT-008

## Goal
Create an encounter from legitimate combat-initiation intent and activate the correct current-Tile participants.

## Scope
- Consume the shared `CombatInitiationIntent` emitted when the player, automation, or non-player behavior commits Engage.
- Also support concealed attack and explicit scripted hostility events through the same typed trigger boundary.
- On start, activate all hostile enemies and player-controlled combatants currently in the Tile, including concealed/stealthed Entities internally.
- Allow an initially non-hostile Tile Entity to be drawn in later.
- Block entry from other Tiles while combat is active.
- Suspend exploration work through the shared action lifecycle:
  - cancel uncommitted actions with no cost;
  - allow committed atomic actions to finish with their real result;
  - then mark the displaced Weave activity Interrupted and begin combat.
- Emit one coalesced combat-start state transaction/boundary.

## Out of scope
- Initiative assignment (T-047).
- Automation's decision to select Engage (T-070/T-119).

## Acceptance criteria
- [ ] Manual Engage, automated Engage, hostile Engage, concealed attack, and explicit event each start an encounter through the typed trigger boundary.
- [ ] All eligible Tile occupants activate, including concealed ones internally.
- [ ] No Entity joins from another Tile.
- [ ] Uncommitted exploration work interrupts with no cost.
- [ ] A committed atomic exploration action keeps its real result; only the owning activity is marked Interrupted afterward.
- [ ] Combat start emits one coalesced state boundary.

## Verification
- Tests: every trigger source, activation coverage, inter-Tile rejection, pre-Commit interruption, committed action completion plus activity interruption, and single-boundary emission.

## Invariants to preserve
- Encounter initiation is a normal gameplay path, never a debug-only transition.
