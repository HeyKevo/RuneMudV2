# T-074 — Reflex priority model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-073
- **Requirements:** PA-WEAVE-007, PA-WEAVE-008, PA-WEAVE-009, PA-EXEC-005

## Goal
Give Reflexes explicit deterministic priority so the highest-priority eligible Reflex always acts first.

## Scope
- Store an explicit priority per enabled Reflex within a Rune Set.
- Evaluate eligible Reflexes in priority order at every normal decision point, before the current Focus continues.
- Enforce that only one action-producing Reflex controls the Character at a time.
- Keep priority stable and reorderable, and preserve it through a model serialization round trip. Real
  save-and-load proof is owned by T-122; do not build a temporary persistence system here.

## Out of scope
- Interruption of running work (T-085).
- Actual persistence (T-120 to T-122).
- The priority list UI (T-093, T-093A).

## Acceptance criteria
- [ ] Reflex priority is explicit, deterministic, and reorderable.
- [ ] With two eligible Reflexes, the higher-priority one acts.
- [ ] Only one action-producing Reflex controls the Character at a time.
- [ ] Reflexes are evaluated before the Focus continues.

## Verification
- Tests: deterministic selection among eligible Reflexes, single-owner enforcement, Reflex-before-Focus
  ordering, and priority preserved across a model serialization or in-memory persistence DTO round trip.

## Invariants to preserve
- Enabled Reflexes are deterministic and priority ordered.
- No task before Phase 12 may claim final save and load verification.
