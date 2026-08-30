# T-028 — Action registry and capability declaration

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027A
- **Architecture contracts:** RM-ARC-006, RM-ARC-007
- **Requirements:** PA-CORE-006, PA-COMBAT-015, PA-EXEC-012

## Goal
Make actions data-driven content that declares its own prerequisites, costs, and target requirements, so new actions do not require changes to the pipeline.

## Scope
- Define an action definition declaring: required target kind or none, range, equipment and Skill prerequisites, resource and Action Point costs, legal contexts (exploration, combat, or both), and result reasons it can produce.
- Register action definitions through the content registry.
- Let the shared validation step read these declarations instead of hard-coding per-action checks.
- Provide an "is currently available, and if not why" query for UI and for Rune palette explanations.

## Out of scope
- Ability content itself (T-058).
- Rune representation of actions (T-070).

## Acceptance criteria
- [ ] A new action can be added through data and validated without editing the pipeline.
- [ ] The availability query returns a specific reason when an action is unavailable.
- [ ] An action requiring a target is not executable without valid target context.

## Verification
- Tests: data-only action addition, availability reasons, and rejection of a target-requiring action with no target context.

## Invariants to preserve
- Action results must be explicit enough for UI, Rune flow, tests, and debug tracing to observe outcome and reason.
