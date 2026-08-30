# T-095 — Progressive disclosure of advanced rule features

- **Phase:** 8 — Authoring UX
- **Depends on:** T-094, T-083, T-084
- **Requirements:** PA-UX-004, PA-EXEC-015, PA-EXEC-020

## Goal
Make multiple conditions, result branches, Routine calls, and explicit exits reachable without forcing them on every beginner rule.

## Scope
- Let a rule row expand to add extra conditions combined with And.
- Let a rule expose result branches for Success, Failed, Unavailable, Interrupted, and Cancelled when the player chooses to expand it.
- Let a rule call a Routine and configure its exit behavior.
- Keep the collapsed view free of this complexity, and make expansion non-destructive.

## Out of scope
- The graph view (T-098).

## Acceptance criteria
- [ ] A beginner rule displays no branch or exit complexity by default.
- [ ] Expanding a rule adds conditions, branches, calls, and exits without changing existing behavior.
- [ ] Collapsing a rule preserves everything configured while expanded.
- [ ] Exit behavior is visible and configurable per Weave.

## Verification
- Run the client and expand a simple rule into a multi-condition, branched, Routine-calling rule; collapse and reopen to confirm nothing is lost.

## Invariants to preserve
- Complexity must arise from combining understandable rules, not from making every rule hard to construct.
