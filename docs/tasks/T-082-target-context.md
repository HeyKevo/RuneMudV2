# T-082 — Target context and target loss

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-081A, T-069
- **Architecture contracts:** RM-ARC-005
- **Requirements:** PA-EXEC-012, PA-EXEC-013, PA-KNOW-003

## Goal
Carry target context from triggers, detections, and selectors into actions, and handle a target becoming invalid mid-execution.

## Scope
- Define how target context flows from a trigger, detection result, or selector into an Action Rune.
- Treat an action requiring a target as not executable when no valid target context exists.
- Detect a target becoming invalid after selection but before completion, and return an appropriate failure with reason Target Lost.
- Continue the Weave flow after target loss rather than halting the runtime.
- Re-resolve selectors against current state at each evaluation instead of caching a target across decision points.

## Out of scope
- Selector authoring (T-069).

## Acceptance criteria
- [ ] An Action Rune with no valid target context is not executable.
- [ ] A target invalidated mid-action produces Target Lost with a displayed reason.
- [ ] Flow continues after target loss.
- [ ] Targets are re-resolved rather than cached across decision points.

## Verification
- Tests: unexecutable-without-context, mid-action target loss, continuation after loss, and re-resolution rather than caching.

## Invariants to preserve
- An action requiring a target is not executable until valid known target context exists.
