# T-081A — Decision-cycle fallthrough and soft-result suppression

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-081, T-020A, T-027A
- **Architecture contracts:** RM-ARC-004, RM-ARC-005
- **Requirements:** PA-EXEC-006, PA-EXEC-008, PA-EXEC-009, PA-EXEC-016, PA-EXEC-017, PA-EXEC-022, PA-EXEC-029

## Goal
Prevent a failed high-priority action from repeatedly starving lower-priority behavior.

## Scope
- Bind each decision cycle to one immutable Known State version and track attempted/suppressed `RuleId`s.
- When an action returns a soft Failed, Unavailable, Cancelled, or other configured soft result without authoritative state change, suppress that rule for the rest of the current cycle and continue below it.
- Preserve suppression through Routine/Reflex Return when no authoritative state changed.
- Start a new cycle and reset attempt tracking only after a committed authoritative state change or a distinct legitimate external trigger published through RM-ARC-004.
- Never treat Return alone as a new cycle.
- Allow a hard movement result to escape to T-087 rather than falling through.
- Prevent a rule from executing twice in one cycle absent an explicit supported construct.
- Trace cycle ID, Known State version, trigger reasons, attempted/suppressed rules, and final selection/idle state.

## Out of scope
- Base condition/priority evaluation (T-081).
- Runaway thresholds (T-088).
- Combat turn cadence (T-089).

## Acceptance criteria
- [ ] No Pickaxe suppresses its rule and a lower-priority rule proceeds in the same cycle.
- [ ] Insufficient Mana does the same during a combat decision.
- [ ] A no-state-change Routine/Reflex Return cannot reset suppression and reselect the same rule.
- [ ] Equipping a Pickaxe commits state, starts a new cycle, and permits mining again.
- [ ] Hard Movement Stop does not fall through.
- [ ] One cycle uses one Known State version and each rule executes at most once.

## Verification
- Tests: both soft failures, Return suppression preservation, real-state reset, hard movement escape, single-version binding, and trace fields.

## Invariants to preserve
- Soft failures remain visible but cannot spin forever in one decision cycle.
