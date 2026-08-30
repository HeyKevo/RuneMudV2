# T-125A — Long-run automation soak

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-125, T-113, T-089, T-107
- **Architecture contracts:** RM-ARC-001, RM-ARC-003, RM-ARC-004, RM-ARC-005, RM-ARC-007, RM-ARC-021
- **Requirements:** PA-EXEC-003, PA-EXEC-029, PA-CORE-005, PA-METRIC-001

## Goal
Use deterministic simulation to expose starvation, stale state, activation leaks, subscription growth, stop-boundary defects, and clock drift.

## Scope
- Run repeated Tile transitions, soft failures, Node respawns, combat entry/exit, nested Routine calls/returns, Reflex interruption, trace buffering, and event subscription churn.
- Assert:
  - recurring soft failures never starve lower priorities;
  - no no-state-change Return resets suppression into a retry loop;
  - activation cursors/call frames return to a bounded baseline and never survive Stop;
  - trace and subscriptions remain bounded;
  - no stale world or Character self-state remains in Known State;
  - one simulation clock remains consistent;
  - Stop immediately blocks new action selection and reaches Off after at most the current committed atomic action;
  - documented memory growth bound is met.
- Record actual measurements and seed/steps.

## Out of scope
- Fixing defects found.
- Broad performance optimization.

## Acceptance criteria
- [ ] The soak is deterministic/reproducible.
- [ ] Every listed metric is measured and recorded.
- [ ] Soft failures and Returns do not starve or spin.
- [ ] Activation/call-frame and subscription counts are bounded.
- [ ] No stale perceived or self-state survives its mutation.
- [ ] Stop begins no new automatic action and reaches Off at the defined boundary.
- [ ] Timer drift and memory stay within documented bounds.

## Verification
- Run the soak and record actual values; failures remain failures rather than relaxed assertions.

## Invariants to preserve
- Indefinite automation cannot rely on busy polling or unbounded runtime state.
