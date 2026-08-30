# T-027A — Action execution lifecycle and control claims

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027
- **Architecture contracts:** RM-ARC-006, RM-ARC-007
- **Requirements:** PA-CORE-001, PA-CTRL-003, PA-CTRL-008, PA-EXEC-014, PA-EXEC-015, PA-EXEC-017

## Goal
Give every action one commitment model, so cancellation, interruption, cost, and charge behavior cannot
differ per action or per caller, and so manual takeover can be decided from what is actually running.

## Scope
- Implement the lifecycle: Requested, Availability Checked, Validated, Committed, Resolving, Completed
  with an `ActionResult`.
- Implement the availability check as a pure, side-effect-free query usable by manual UI, the Rune palette,
  and automation rule selection.
- Apply the pre-alpha cost policy: nothing consumed before Commit; declared costs and limited-use charges
  consumed or reserved exactly once at Commit; post-Commit interruption returns `Interrupted` with no
  default refund.
- Apply effects atomically at resolution. Staged or partial effects are not required for pre-alpha, but the
  definition must be able to declare them later.
- Map an unexpected implementation exception to an explicit `Failed` result with a reason and a trace entry.
- Add control claims to the action definition using an extensible set: Movement, Interaction, Combat Action,
  Target Selection, Reaction, Inventory/Equipment.
- Expose the active and pending automated action's claims so conflict detection can query them.
- Require each action definition to declare availability requirements, cost policy, commit point,
  interruptibility, control claims, effect definitions, and result and failure policy.
- Trace every lifecycle stage transition.

## Out of scope
- Individual actions (T-029 to T-032).
- Takeover behavior on conflict (T-092).
- Combat turn authority (T-047A).

## Acceptance criteria
- [ ] The availability check runs with no observable side effect and is reusable by every caller.
- [ ] Cancelling before Commit consumes no AP, resource, Item, or limited-use charge.
- [ ] Commit consumes declared costs and charges exactly once, verified against a double-commit attempt.
- [ ] Interrupting after Commit returns `Interrupted` and does not refund by default.
- [ ] An action definition missing a required declaration fails registration with a clear reason.
- [ ] Claims are queryable for the currently executing and pending automated action.
- [ ] An unexpected exception becomes `Failed` with a reason, never `Success` and never silently skipped.

## Verification
- Tests: side-effect-free availability, pre-commit cancellation consuming nothing, exactly-once commit,
  post-commit interruption semantics, atomic effect application, incomplete-definition rejection, claim
  querying, and exception mapping. Confirm every stage emits a trace entry.

## Invariants to preserve
- One authoritative gameplay action path per capability.
- Action source is recorded for tracing but never changes legality, cost, outcome, or progression.
- Never turn an unexpected implementation exception into a gameplay `Success`.
