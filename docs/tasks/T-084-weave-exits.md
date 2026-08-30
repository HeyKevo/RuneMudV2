# T-084 — Weave exit runtime behavior

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-083, T-071
- **Architecture contracts:** RM-ARC-005, RM-ARC-009, RM-ARC-021
- **Requirements:** PA-EXEC-018, PA-EXEC-019, PA-EXEC-020, PA-WEAVE-006

## Goal
Implement Return, Complete, Switch Focus, and Stop without conflating normal Routine return with resuming interrupted work.

## Scope
- Routine Return: return a typed result to the active Call Routine frame and route the caller's result output exactly once.
- Reflex Return: discard the Reflex activation and freshly reevaluate the current Focus/current logical objective state. Do not restore a displaced Routine call site or node cursor.
- Complete: mark the current objective complete. A completed Focus with no Switch leaves automation active, idle, monitoring Reflexes, and alerts that no Focus is running.
- Switch Focus: select by stable `WeaveId`, clear incompatible Focus logical state, and begin at the new entry.
- Stop: request the shared runtime stop coordinator and alert the player.
- Preserve same-cycle suppression when an exit causes no state change.
- Trace exit, result, source activation, and receiver.

## Out of scope
- Higher-priority interruption mechanics (T-085).
- Editor presentation (T-095).

## Acceptance criteria
- [ ] Routine Return routes the caller's matching result output.
- [ ] Reflex Return reevaluates Focus and never restores a discarded call site.
- [ ] Complete produces the defined idle/monitoring state and alert.
- [ ] Switch Focus resolves by stable ID and starts at entry.
- [ ] Return without state change preserves current-cycle suppression.
- [ ] Stop prevents another automatic action and reaches Off through the shared boundary.
- [ ] Every exit is traced.

## Verification
- Tests: normal Routine return branch, Reflex return after displaced Routine, Complete, Switch Focus, suppression preservation, Stop boundary, and traces.

## Invariants to preserve
- PA-EXEC-019 prohibits resuming interrupted/stopped work; it does not prohibit a normal synchronous Routine return.
