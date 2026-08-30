# T-083 — Action result propagation and branching

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-082, T-027
- **Requirements:** PA-EXEC-014, PA-EXEC-015, PA-EXEC-016, PA-EXEC-017, PA-EXEC-022

## Goal
Propagate action and Routine results into the Weave, allow advanced Weaves to branch on them, and keep ordinary failures soft.

## Scope
- Propagate Success, Failed, Unavailable, Interrupted, and Cancelled, with reasons, from actions and called Routines back into the calling Weave.
- Allow a Weave to branch or choose an exit based on the result, without forcing simple rules to display that complexity.
- On an ordinary failure, display a concise message, write a trace entry, return the result, and continue to the next appropriate rule or exit.
- On Unavailable, continue so lower-priority alternatives can be considered.
- Ensure missing tools, insufficient resources, depleted Nodes, and unavailable Skills never stop the entire runtime.

## Out of scope
- Movement Stop, which is deliberately a hard failure (T-087).

## Acceptance criteria
- [ ] All five results propagate with their reasons.
- [ ] An advanced Weave can branch on a result; a simple rule need not expose it.
- [ ] Mine with no Pickaxe displays No Pickaxe, traces, and continues.
- [ ] Insufficient resources return Unavailable and evaluation continues.

## Verification
- Tests: propagation of each result, branching on a result, the No Pickaxe continue path, and the Unavailable fallback path.

## Invariants to preserve
- Ordinary failures remain observable without automatically terminating the runtime.
