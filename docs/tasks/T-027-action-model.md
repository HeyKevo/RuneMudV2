# T-027 — Action request, validation, and result model

- **Phase:** 3 — Shared action layer
- **Depends on:** T-021, T-007
- **Architecture contracts:** RM-ARC-006, RM-ARC-007
- **Requirements:** PA-CORE-001, PA-CTRL-003, PA-EXEC-014, PA-EXEC-015, PA-EXEC-016

## Goal
Define the request, result, and routing types of the single authoritative action pipeline that both manual
input and Rune automation use. This is the spine of the manual/automation parity contract. The execution
lifecycle built on these types is owned by T-027A.

## Scope
- Define an action request carrying the action definition, the target context, the requesting source (manual or automation), and parameters.
- Define the result set: Success, Failed, Unavailable, Interrupted, Cancelled, each able to carry a specific machine-readable reason and a displayable message.
- Implement validate-then-resolve: every request is validated against current authoritative state before it resolves, regardless of source.
- Ensure the requesting source is recorded for tracing but never changes legality, cost, outcome, or progression.
- Write a trace entry for every request and every result.

## Out of scope
- The execution lifecycle, availability checking, commit points, cost and charge policy, interruption
  semantics, and control claims (T-027A).
- Individual actions (T-029 to T-032).
- Result branching in Weaves (T-083).

## Acceptance criteria
- [ ] Manual and automated requests for the same action under the same state produce the same legality decision and the same result.
- [ ] Every result carries a reason where one is useful, such as No Pickaxe, Insufficient Mana, Target Lost, Player Override.
- [ ] An unexpected implementation exception surfaces as an explicit failure, never as Success and never silently skipped.
- [ ] Every request and result is traced.

## Verification
- Tests: manual/automation parity for legality and result, full result-set coverage with reasons, exception mapped to explicit failure, trace emission.

## Invariants to preserve
- One authoritative gameplay action path per capability; no separate manual-versus-automation rules that can drift.
