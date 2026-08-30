# T-071 — Call, flow, and exit Runes

- **Phase:** 6 — Rune content model
- **Depends on:** T-070, T-063A
- **Architecture contracts:** RM-ARC-009, RM-ARC-021
- **Requirements:** PA-EXEC-015, PA-EXEC-018, PA-EXEC-019, PA-EXEC-020, PA-WEAVE-011

## Goal
Author the Runes that call reusable Routines and terminate or redirect Weave activations with explicit semantics.

## Scope
- Author `Call Routine` as the sole call Rune. It references a target Routine by stable `WeaveId`, invokes it, and exposes typed result outputs for advanced branching.
- Author Return, Complete, Switch Focus, and Stop.
- Define context-sensitive Return metadata:
  - Routine Return carries a result to its active Call Routine node;
  - Reflex Return requests fresh evaluation of the current Focus;
  - Return never restores an activation previously discarded by interruption or Stop.
- Define Complete as objective completion, Switch Focus by stable `WeaveId`, and Stop as full runtime stop plus alert.
- Make result outputs and exit configuration visible to editors.

## Out of scope
- Canonical activation/call-frame representation (T-072).
- Reference integrity/deletion behavior (T-072A).
- Runtime exit enforcement (T-083/T-084/T-085).
- Recursion validation (T-075).

## Acceptance criteria
- [ ] Call Routine and all four exits exist with typed parameters.
- [ ] Routine targets and Switch Focus targets use stable `WeaveId`, never display names.
- [ ] Call Routine exposes Routine result outputs without being categorized as a gameplay Action Rune.
- [ ] Return metadata distinguishes normal Routine return from return after an interrupting Reflex.
- [ ] No exit contains a persistable resume/instruction-pointer field.
- [ ] Exit configuration is available to the editor model.

## Verification
- Tests: Rune presence/categories, stable target reference payloads, typed result outputs, Return contexts, and absence of persistable resume data.

## Invariants to preserve
- A normal Routine result can branch; a stopped or interrupted activation is never resumed.
