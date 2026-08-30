# T-077 — Automation capacity model

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-076, T-066
- **Requirements:** PA-RUNE-008, PA-RUNE-009, PA-RUNE-010, PA-VALID-002

## Goal
Constrain the active Rune Set with a visible capacity limit, using a simple configurable model that is explicitly a placeholder.

## Scope
- Implement a configurable capacity-point or active-Rune limit computed from the active Rune Set.
- Expose current usage and the limit for display.
- Prevent activation of a Rune Set that exceeds the limit, with a specific reason.
- Keep the formula and its numbers in configuration data so they can be replaced without touching gameplay code.

## Out of scope
- The final capacity and progression formula, which is deferred.

## Acceptance criteria
- [ ] Current usage and the limit are queryable for UI.
- [ ] Activating an over-capacity Rune Set is blocked with a specific reason.
- [ ] The formula and values live in configuration, not in scattered constants.

## Verification
- Tests: usage computation, over-capacity activation blocked, and formula replacement without gameplay code changes.

## Invariants to preserve
- Pre-alpha capacity numbers and formula are tuning placeholders, not permanent progression rules.
