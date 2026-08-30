# T-073 — Weave roles and entry points

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-072
- **Requirements:** PA-WEAVE-002, PA-WEAVE-003, PA-WEAVE-004, PA-WEAVE-005, PA-WEAVE-006, PA-WEAVE-011

## Goal
Give every Weave one of the three roles, without constraining the player to a fixed catalogue of Weaves per role.

## Scope
- Assign each Weave exactly one role: Focus, Reflex, or Routine.
- Allow unlimited saved Weaves of each role, freely named by the player.
- Enforce that only one Focus owns normal automated activity at a time.
- Ensure a Focus begins at its entry point whenever it is selected or switched to.
- Allow a Routine to be called from a Focus, a Reflex, or another Routine.

## Out of scope
- Reflex priority (T-074) and call-graph validation (T-075).

## Acceptance criteria
- [ ] Every Weave carries exactly one role.
- [ ] Multiple saved Weaves of each role coexist with player-chosen names.
- [ ] Only one Focus can own normal activity at any moment.
- [ ] Switching to a Focus starts it at its entry point rather than mid-Weave.

## Verification
- Tests: role assignment, multiple saved Weaves per role, single-Focus enforcement, and entry-point start on switch.

## Invariants to preserve
- Do not implement a fixed catalogue of one Weave per hard-coded category.
