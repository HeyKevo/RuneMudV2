# T-131 — Scenario F: soft task failure

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-130, T-083, T-030
- **Requirements:** PA-GATHER-003, PA-EXEC-016, PA-EXEC-022

## Goal
Prove an ordinary task failure displays, traces, changes nothing, and lets automation continue.

## Scope
Execute and verify the scenario end to end:

1. Detect an Iron Node while no Pickaxe is available.
2. Trigger the mining Reflex or Routine.

Verify that No Pickaxe is displayed and traced, the Node is unchanged, and automation continues to another rule rather than stopping globally. Add an automated integration test.

## Acceptance criteria
- [ ] No Pickaxe is displayed to the player and written to the trace.
- [ ] The Node remains available and produces no output.
- [ ] The Automation Runtime keeps running.
- [ ] A lower-priority rule proceeds afterward.

## Verification
- Automated integration test plus a client run. Record the exact result of each.

## Pass condition
No Pickaxe is displayed and traced, the Node is unchanged, and automation continues to another rule rather than stopping globally.
