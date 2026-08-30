# T-137 — Scenario L: out-of-combat save and reload

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-136, T-124A
- **Architecture contracts:** RM-ARC-001, RM-ARC-009, RM-ARC-013, RM-ARC-015, RM-ARC-023
- **Requirements:** PA-SAVE-002, PA-SAVE-003, PA-SAVE-004, PA-SET-002, PA-RUNE-007

## Goal
Prove the complete persisted configuration/state contract and the explicit no-combat save boundary.

## Scope
- Create/rename custom Weaves and a Rune Set; gain Skills, Items, charges; generate and leave a Seal in a coherent exploration state.
- Save through player UI while no combat encounter is active, close, and reload.
- Verify IDs/references, Reaction mode, exit knowledge, selected set, timers, Seal identity/graph, and automation Off.
- Start automation after load and verify fresh runtime.
- Begin combat and attempt Save between turns and at a Reaction window; verify it is disabled with reason and no save file/queue is created.
- End combat and verify Save becomes available again.

## Acceptance criteria
- [ ] All required Character/world/automation configuration restores.
- [ ] Stable IDs and rename-safe references survive.
- [ ] Selected Rune Set and Reaction mode persist; transient queued selection does not.
- [ ] Exit knowledge and durable timer state restore.
- [ ] Automation loads Off and starts fresh.
- [ ] Save is unavailable throughout combat and available after conclusion.
- [ ] No pending manual command, encounter/snapshot/Reaction/runtime state is serialized.

## Verification
- Full automated round trip plus player-facing client flow and combat-boundary attempts.

## Pass condition
Out-of-combat state restores coherently without restoring combat or automation execution.
