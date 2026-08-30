# T-125 — Session metrics

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-124, T-021
- **Architecture contracts:** RM-ARC-001
- **Requirements:** PA-METRIC-001, PA-METRIC-002, PA-KNOW-005

## Goal
Track and display session or rolling rates as player feedback, structurally separated from Rune decision-making.

## Scope
- Track and display at minimum: Skill experience per hour, a gathered resource per hour, enemies defeated per hour, and successful actions per hour.
- Compute rates over the current session or a rolling window using the authoritative simulation and session
  clock from T-005A, never an independent engine timer (RM-ARC-001).
- Keep metrics entirely outside the Known State facade, so no Rune selector or condition can read them, and
  enforce that Automation cannot compile against the Metrics API through the T-004 dependency check.
- Display them somewhere readable without cluttering the main play view.

## Out of scope
- Long-term analytics storage and telemetry.

## Acceptance criteria
- [ ] All four listed rates are tracked and displayed.
- [ ] Metrics accumulate identically under manual and automated play.
- [ ] No Rune condition or selector can access a metric, enforced structurally by the dependency check.
- [ ] Rates are computed from the authoritative clock and advance deterministically in a headless test.
- [ ] No metrics window uses an independent engine timer.
- [ ] The display does not clutter the main play view.

## Verification
- Tests: rate computation, manual and automated parity, and a structural check that Automation code cannot reach the metrics API. Client run: confirm the display.

## Invariants to preserve
- Historical rates are player feedback and must not become Rune decision memory.
