# T-081A — Decision-cycle fallthrough and soft-failure suppression

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-081, T-020A, T-027A
- **Architecture contracts:** RM-ARC-004, RM-ARC-005
- **Requirements:** PA-EXEC-006, PA-EXEC-008, PA-EXEC-009, PA-EXEC-016, PA-EXEC-022, PA-EXEC-029

## Goal
Stop a soft failure from starving everything below it. A rule that just failed without changing anything
must not be re-selected inside the same decision cycle.

## Scope
- Give each decision cycle an ID and bind it to exactly one committed Known State version from T-020A.
- Track, per cycle, which rules have been attempted.
- When an attempted action returns a soft result without producing an authoritative state change, mark that
  rule attempted for the remainder of the cycle and continue evaluating below it.
- Prevent any rule from executing twice in one decision cycle unless an explicit supported construct
  requires it; the pre-alpha has no general loop Rune.
- Reset attempt tracking when a new decision boundary is produced by an authoritative state change or
  another legitimate trigger.
- Distinguish continuing within the current cycle from scheduling a new cycle.
- Trace the decision-cycle ID, Known State version, coalesced trigger reasons, attempted and suppressed rule
  IDs, and the selected action or idle result.

## Out of scope
- Priority selection and condition evaluation themselves (T-081).
- Runaway protection thresholds (T-088).
- Combat turn decision cadence (T-089).

## Acceptance criteria
- [ ] `Iron Detected -> Mine -> Failed: No Pickaxe` suppresses that rule for the rest of the cycle and a
      lower-priority rule proceeds.
- [ ] `Health < 50% -> Heal -> Unavailable: Insufficient Mana` falls through to a lower-priority combat rule.
- [ ] The suppressed rule is not immediately reselected by a freshly scheduled cycle with no state change.
- [ ] Equipping the Pickaxe changes state, opens a new cycle, and mining becomes eligible again.
- [ ] A rule cannot execute twice within one decision cycle.
- [ ] One decision cycle evaluates against exactly one Known State version.
- [ ] Traces carry cycle ID, Known State version, coalesced reasons, and attempted and suppressed rule IDs.

## Verification
- Tests: No Pickaxe fallthrough, Insufficient Mana fallthrough, no same-cycle reselection, new-cycle
  eligibility after a real state change, single-execution enforcement, one-version-per-cycle binding, and
  trace field content.

## Invariants to preserve
- Ordinary failures remain observable without terminating the runtime.
- Behavior is determined by rule priority, never by event emission order.
