# T-033 — Manual input routed through the action layer

- **Phase:** 3 — Shared action layer
- **Depends on:** T-029, T-030, T-031, T-032
- **Architecture contracts:** RM-ARC-006, RM-ARC-007
- **Requirements:** PA-CTRL-001, PA-CTRL-002, PA-CTRL-003, PA-CORE-002

## Goal
Give the player direct manual control of the Character, with every command entering the same action pipeline automation uses.

## Scope
- Implement the input layer for continuous movement, cardinal transitions, interaction with a nearby target, gathering, opening and looting, and inventory use.
- Route every command through the T-027 pipeline with source marked manual.
- Consume the target context produced by the player-facing selection control in T-044C, so the player cannot
  interact with content the Character has not perceived. This task defines the contract and consumes it; the
  player-facing selection interaction itself is owned by T-044C.
- Declare the control claims each manual command requires, so conflict detection in T-092 can compare them
  against the claims of the active or pending automated action (RM-ARC-007).
- Ensure manual play is fully viable with no Weave present.

## Out of scope
- Manual combat control (T-062).
- The player-facing target selection and cycling interaction (T-044C).
- Inventory and equipment screens (T-044A).
- Manual takeover of running automation (T-092).

## Acceptance criteria
- [ ] The player can move, transition Tiles, gather, open and loot, and use Items with no Weave configured.
- [ ] No manual command bypasses the shared validation path.
- [ ] Manual interaction targets come from Known State, through the T-044C selection contract.
- [ ] Every manual command declares the control claims it requires.

## Verification
- Tests plus a manual run of the client: exercise each manual capability and confirm each traces a request through the shared pipeline.

## Invariants to preserve
- Manual play is always viable without a Rune Weave.
