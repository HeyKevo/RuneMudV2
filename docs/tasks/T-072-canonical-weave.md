# T-072 — Canonical Weave and transient activation representation

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-071, T-064, T-063A
- **Architecture contracts:** RM-ARC-009, RM-ARC-021
- **Requirements:** PA-EXEC-001, PA-EXEC-002, PA-EXEC-015, PA-UX-006, PA-WEAVE-001, PA-WEAVE-011

## Goal
Define one canonical saved behavior graph and the minimal transient activation model required to execute it. Simple rules and advanced graphs must remain one scripting system.

## Scope
- Define a saved Weave with `WeaveId`, exactly one entry, Rune instances with `RuneInstanceId`, rules with `RuleId`, typed connections, deterministic order, result branches, Routine calls, and exits.
- Represent a simple ordered rule as a recognizable shape in the same graph.
- Support create, name, edit, duplicate, save, enable, disable, and delete at the model boundary.
- Keep saved definitions entirely separate from runtime activation state.
- Define transient `WeaveActivation` and acyclic Routine call-frame types:
  - an uninterrupted Routine may hold a current node cursor;
  - a call frame stores caller activation, Call Routine Rune, and result-routing outputs;
  - none of this is serializable or part of the saved Weave.
- Provide an extension point for transient Focus logical objective state, including route progress, without treating it as a graph instruction pointer.

## Out of scope
- Reference resolution/deletion blocking (T-072A).
- Runtime evaluation and interruption behavior (T-079 onward).
- Player-facing editors (T-093 onward).

## Acceptance criteria
- [ ] A saved Weave has stable IDs, one entry, and deterministic inspectable order.
- [ ] Simple rule and graph views address the same underlying object.
- [ ] Result branches and Routine call targets are represented canonically.
- [ ] A transient Routine activation can express a multi-step uninterrupted call and return route.
- [ ] Saved definitions contain no activation cursor, call frame, or runtime objective state.
- [ ] Runtime activation types cannot be serialized by the save-model serializer.

## Verification
- Tests: one-entry enforcement, deterministic order, rule/graph identity, result/call representation, multi-step transient activation shape, and structural separation from persistence.

## Invariants to preserve
- Transient execution support is allowed; persistence or restoration of stopped/interrupted execution is not.
