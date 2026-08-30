# T-132 — Scenario G: tactical automated combat

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-131, T-089, T-116, T-047A
- **Architecture contracts:** RM-ARC-010, RM-ARC-012
- **Requirements:** PA-COMBAT-029, PA-COMBAT-027, PA-COMBAT-026, PA-CORE-005

## Goal
Prove automated combat makes deterministic, legal, spatially aware decisions and re-evaluates within the turn.

## Scope
Execute and verify the scenario end to end:

1. Begin combat with at least three visible hostiles, positioned so two are adjacent and three fit a valid multi-target pattern.
2. Allow automation to control the Character's turn.

Verify the Combat Routine evaluates deterministic priorities, selects a legal spatial action such as
Whirlwind or Forked Lightning, spends the appropriate resources, and reevaluates remaining Action Points and
movement afterward.

Also verify turn authority and enemy turns:

1. A directly submitted out-of-turn ordinary `ActionRequest` is rejected identically for Manual, non-player AI, and Rune-automation sources. This test bypasses the player command-intent layer deliberately; normal player UI input follows T-047B.
2. Enemy turns execute through the generic turn driver and terminate reliably.

Add an automated integration test on a fixed layout.

## Acceptance criteria
- [ ] The routine evaluates its rules in deterministic priority order.
- [ ] It selects a legal multi-target action appropriate to the layout.
- [ ] Resources are spent correctly and Unavailable actions fall through.
- [ ] It reevaluates after the action and continues or ends the turn.
- [ ] The same layout produces the same decision every run.
- [ ] Direct out-of-turn ActionRequests are rejected for Manual, AI, and automation sources alike, while normal player UI input remains governed by the deferred-intent contract.
- [ ] Enemy turns execute and terminate; the encounter never stalls on an enemy turn.

## Verification
- Automated integration test on a fixed layout and seed, plus a client run. Record the exact result of each.

## Pass condition
The Combat Routine evaluates deterministic priorities, selects a legal spatial action, spends the appropriate resources, and reevaluates remaining Action Points and movement afterward.
