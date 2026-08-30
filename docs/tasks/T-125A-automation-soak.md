# T-125A — Long-run automation soak

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-125, T-113, T-089, T-107
- **Architecture contracts:** RM-ARC-001, RM-ARC-004, RM-ARC-005
- **Requirements:** PA-EXEC-003, PA-EXEC-029, PA-CORE-005, PA-METRIC-001

## Goal
Run automation long enough, deterministically, to expose the failures that only appear over time: starvation,
leaks, stale targets, and clock drift.

## Scope
- Drive a long session using deterministic simulation steps advanced through the T-005A clock, never a vague
  wall-clock wait.
- Cover repeated Tile transitions, soft action failures, Node respawn, combat entry and exit, rule
  evaluation, trace buffering, and event subscription churn.
- Measure and assert across the run, at minimum:
  - no repeated soft-failure starvation of lower-priority rules;
  - no unbounded trace growth;
  - no growth in active event subscriptions across cycles;
  - no stale target retained after loss or concealment;
  - no timer drift between systems, confirming a single authoritative clock;
  - automation remains responsive to Stop throughout;
  - memory growth stays within a documented expected bound for the chosen engine and runtime.
- Record the documented memory bound and the observed figure, not a pass assertion alone.

## Out of scope
- Fixing any defect the soak reveals; findings become follow-up work.
- Performance tuning and profiling beyond the stated bounds.

## Acceptance criteria
- [ ] The soak advances through deterministic simulation steps and is reproducible.
- [ ] Every listed condition is measured and its real observed value recorded.
- [ ] A soft failure recurring across many cycles never starves lower-priority behavior.
- [ ] Trace buffer and event subscription counts are bounded across the run.
- [ ] No stale target survives a loss or concealment event.
- [ ] Stop takes effect promptly at any point in the run.
- [ ] The memory bound is documented and the observed growth is reported against it.

## Verification
- Run the deterministic soak and record the actual measurements for each condition. Report failures
  explicitly rather than relaxing a bound to pass.

## Invariants to preserve
- Do not implement polling loops that busy-spin.
- One authoritative simulation clock; no independent engine timers.
