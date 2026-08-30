# T-075 — Routine calls and acyclic call-graph validation

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-073, T-071
- **Requirements:** PA-WEAVE-012, PA-EXEC-027, PA-EXEC-028, PA-VALID-002

## Goal
Allow Routines to call other Routines while rejecting every direct and indirect recursive chain before activation or save.

## Scope
- Implement call resolution from a Focus, Reflex, or Routine to a target Routine.
- Build the call graph across all referenced Weaves and detect cycles of any length.
- Reject direct self-calls and indirect cycles, naming the specific chain in the error.
- Detect a missing referenced Routine or Focus as its own distinct error.
- Provide no general loop Rune; repetition comes from route looping and normal reevaluation.

## Out of scope
- Result branching (T-083) and runaway protection (T-088).

## Acceptance criteria
- [ ] A Routine may call another Routine when the graph stays acyclic.
- [ ] A direct self-call is rejected with a specific reason.
- [ ] An indirect cycle of three or more Weaves is rejected and the chain is named.
- [ ] A missing referenced Weave is a distinct, clearly reported error.

## Verification
- Tests: legal nested calls, direct recursion rejection, indirect three-Weave cycle rejection with chain naming, and missing-reference error.

## Invariants to preserve
- Validate the Routine call graph for direct and indirect recursion before activating or saving an executable configuration.
