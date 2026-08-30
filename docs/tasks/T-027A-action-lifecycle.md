# T-027A — Action execution lifecycle and outcome semantics

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027
- **Architecture contracts:** RM-ARC-005, RM-ARC-006
- **Requirements:** PA-CORE-001, PA-CTRL-003, PA-EXEC-014, PA-EXEC-015, PA-EXEC-016, PA-EXEC-017

## Goal
Give every action one lifecycle so addressability, preflight failures, commitment, costs, charges, and interruption cannot differ by caller or action type.

## Scope
- Implement `Requested -> Addressability Checked -> Preflight Validated -> Committed -> Resolving -> Completed`.
- Implement side-effect-free addressability checking for broad context and required target context. A target-requiring request with no valid target is not addressable.
- Implement side-effect-free preflight that returns `Ready` or the typed immediate result/reason the submitted request would produce, such as `Failed: No Pickaxe` or `Unavailable: Insufficient Mana`.
- When an addressable request is submitted, emit its typed preflight failure as the action result; do not silently omit it.
- Consume AP, resources, Items, and limited-use Rune charges exactly once at Commit, after target and prerequisites validate.
- Before Commit, explicit cancellation returns Cancelled and external displacement may return Interrupted; both consume nothing.
- After Commit, let an atomic pre-alpha action finish and return its real Success or Failed result. Report any later control transfer as interruption of the owning Weave activity, not as a false Interrupted action result.
- Permit post-Commit action interruption only through a future staged-effect definition with an explicit partial-result policy. Do not implement staged effects for pre-alpha.
- Convert unexpected implementation exceptions into explicit Failed results with trace data.
- Require each action definition to declare addressability, preflight requirements, costs, commit point, interruptibility, effects, and failure policy. T-027B extends that definition with control claims.
- Trace every lifecycle transition.

## Out of scope
- Action control claims and stop coordination (T-027B).
- Individual actions (T-029 through T-032A).
- Combat authority (T-047A).

## Acceptance criteria
- [ ] Addressability and preflight checks are side-effect free.
- [ ] A missing required target is not addressable.
- [ ] A submitted addressable action with a missing tool or insufficient resource returns the corresponding typed result and message.
- [ ] Cancelling or interrupting before Commit consumes nothing.
- [ ] Commit consumes declared costs and charges exactly once, including under a duplicate-commit attempt.
- [ ] A committed atomic action finishes with its real outcome; a later activity interruption cannot overwrite that result.
- [ ] An incomplete action definition fails registration clearly.
- [ ] An unexpected exception becomes Failed and is traced.

## Verification
- Tests: addressability, side-effect-free preflight, observable No Pickaxe and Insufficient Mana results, pre-Commit Cancelled/Interrupted, exactly-once Commit, committed-success followed by activity interruption, incomplete-definition rejection, and exception mapping.

## Invariants to preserve
- Mutable gameplay prerequisites produce observable action results instead of silently disappearing from rule evaluation.
- Atomic effects that committed are never rolled back or mislabeled as Interrupted.
