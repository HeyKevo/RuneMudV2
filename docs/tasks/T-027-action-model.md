# T-027 — Action request, result, and routing model

- **Phase:** 3 — Shared action layer
- **Depends on:** T-021, T-007
- **Architecture contracts:** RM-ARC-006
- **Requirements:** PA-CORE-001, PA-CTRL-003, PA-EXEC-014, PA-EXEC-015, PA-EXEC-016

## Goal
Define the shared request and result types used by manual input, non-player behavior, and Rune automation. This is the parity spine; execution lifecycle is implemented in T-027A.

## Scope
- Define an action request carrying action definition ID, target context, requesting Entity, source, parameters, and execution context.
- Define `ActionResult`: Success, Failed, Unavailable, Interrupted, and Cancelled, each with a machine-readable reason and optional player-facing message.
- Keep action outcome separate from a later interruption of the owning Weave activity.
- Record source for trace attribution, never for different legality, cost, outcome, or progression.
- Define structured addressability and preflight result types consumed by T-027A.
- Trace every request and final result.

## Out of scope
- Commit, cost, charge, cancellation, and interruption semantics (T-027A).
- Control claims and stop coordination (T-027B).
- Individual actions (T-029 through T-032A).
- Result branching in Weaves (T-083).

## Acceptance criteria
- [ ] Manual, AI, and automation requests use the same request and result types.
- [ ] Every standard result can carry a specific reason such as No Pickaxe, Insufficient Mana, Target Lost, or Player Override.
- [ ] Action outcome and owning-activity interruption are representable separately.
- [ ] Source attribution cannot change action rules.
- [ ] Every request and result is traced.

## Verification
- Tests: caller-source parity, full result-set coverage, reason payloads, outcome-versus-activity-interruption distinction, and trace emission.

## Invariants to preserve
- One authoritative gameplay action path per capability.
