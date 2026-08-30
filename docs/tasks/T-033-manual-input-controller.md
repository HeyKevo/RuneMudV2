# T-033 — Manual input routed through the action layer

- **Phase:** 3 — Shared action layer
- **Depends on:** T-029, T-030, T-031, T-032
- **Requirements:** PA-CTRL-001, PA-CTRL-002, PA-CTRL-003, PA-CORE-002

## Goal
Give the player direct manual control of the Character, with every command entering the same action pipeline automation uses.

## Scope
- Implement the input layer for continuous movement, cardinal transitions, interaction with a nearby target, gathering, opening and looting, and inventory use.
- Route every command through the T-027 pipeline with source marked manual.
- Provide target selection for interactions from Known State, so the player cannot interact with content the Character has not perceived.
- Ensure manual play is fully viable with no Weave present.

## Out of scope
- Manual combat control (T-062).
- Manual takeover of running automation (T-092).

## Acceptance criteria
- [ ] The player can move, transition Tiles, gather, open and loot, and use Items with no Weave configured.
- [ ] No manual command bypasses the shared validation path.
- [ ] Manual interaction targets come from Known State.

## Verification
- Tests plus a manual run of the client: exercise each manual capability and confirm each traces a request through the shared pipeline.

## Invariants to preserve
- Manual play is always viable without a Rune Weave.
