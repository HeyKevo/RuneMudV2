# T-075 — Routine calls, result routes, and acyclic call validation

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-073, T-071, T-072A
- **Architecture contracts:** RM-ARC-009, RM-ARC-021
- **Requirements:** PA-WEAVE-011, PA-WEAVE-012, PA-EXEC-015, PA-EXEC-027, PA-EXEC-028, PA-VALID-002

## Goal
Allow nested reusable Routines with result routing while rejecting every recursive call graph.

## Scope
- Resolve Focus/Reflex/Routine calls to target Routines by stable ID.
- Support a normal nested call returning to the active Call Routine node's result outputs.
- Build the saved call graph and reject direct or indirect cycles of any length.
- Report missing targets separately from recursion.
- Preserve display-name independence.
- Provide no general loop Rune.

## Out of scope
- Runtime continuation and interruption (T-083/T-085).
- Runaway evaluation protection (T-088).

## Acceptance criteria
- [ ] Legal acyclic nested calls resolve and expose result branches.
- [ ] Direct and indirect recursion are rejected with the full cycle named.
- [ ] Missing references have a distinct error.
- [ ] Rename and duplicate display names do not affect resolution.

## Verification
- Tests: nested A->B->C return/result shape, direct recursion, three-Weave cycle, missing ID, rename safety, and duplicate names.

## Invariants to preserve
- Repetition is explicit; arbitrary recursive calls are prohibited.
