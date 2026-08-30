# T-131 — Scenario F: soft task failure

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-130, T-083, T-030, T-081A, T-044A
- **Architecture contracts:** RM-ARC-005
- **Requirements:** PA-GATHER-003, PA-EXEC-016, PA-EXEC-022

## Goal
Prove an ordinary task failure displays, traces, changes nothing, and lets automation continue.

## Scope
Execute and verify the scenario end to end:

1. Detect an Iron Node while no Pickaxe is available.
2. Trigger the mining Reflex or Routine.

Verify that No Pickaxe is displayed and traced, the Node is unchanged, and automation continues to another
rule rather than stopping globally. Then verify the fallthrough and recovery behavior in detail:

1. `No Pickaxe` is attempted at most once within one decision cycle.
2. The same failed Reflex does not immediately retrigger on a freshly scheduled cycle with no state change.
3. Lower-priority movement proceeds.
4. After the Pickaxe is equipped through the player-facing inventory UI, the resulting inventory and Known
   State change opens a new cycle and mining becomes eligible again.
5. An `Insufficient Mana` Heal similarly falls through to a lower-priority combat rule.

Add an automated integration test covering all five.

## Acceptance criteria
- [ ] No Pickaxe is displayed to the player and written to the trace.
- [ ] The Node remains available and produces no output.
- [ ] The Automation Runtime keeps running.
- [ ] A lower-priority rule proceeds afterward.
- [ ] `No Pickaxe` is attempted at most once per decision cycle and does not immediately retrigger.
- [ ] Equipping the Pickaxe opens a new cycle and mining becomes eligible again.
- [ ] `Insufficient Mana` on Heal falls through to a lower-priority combat rule.
- [ ] No soft failure starves lower-priority behavior.

## Verification
- Automated integration test plus a client run. Record the exact result of each.

## Pass condition
No Pickaxe is displayed and traced, the Node is unchanged, and automation continues to another rule rather than stopping globally.
