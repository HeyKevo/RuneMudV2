# T-043 — Interaction feedback and floating failure messages

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-041, T-034
- **Architecture contracts:** RM-ARC-005, RM-ARC-006
- **Requirements:** PA-UI-005, PA-UI-006

## Goal
Give the player clear, immediate feedback for every interaction outcome, including concise floating failure messages.

## Scope
- Show feedback when an interaction begins, succeeds, fails, becomes unavailable, or is interrupted.
- Render concise failure messages such as No Pickaxe, Insufficient Mana, Target Lost, and No North Exit near the relevant action or in a prominent notification area.
- Source all text from the reason catalogue in T-034.
- Handle rapid repeated failures without spamming or hiding the message.
- Show feedback for a soft failure that was suppressed for the remainder of a decision cycle, so a
  fallthrough reads as a decision rather than as nothing happening.
- Provide the feedback surface the target-selection control in T-044C uses for selected-target state.

## Out of scope
- Automated decision explanation (T-105).
- Player-facing target selection and cycling itself (T-044C).

## Acceptance criteria
- [ ] Each of the five outcome categories produces visible feedback.
- [ ] Failure messages appear near the action or in a prominent area and are readable.
- [ ] Repeated identical failures remain legible.
- [ ] A suppressed-and-fallen-through soft failure is visible to the player, not silent.

## Verification
- Run the client and trigger a mining attempt with no Pickaxe and a movement attempt through a missing exit; confirm both messages appear.

## Invariants to preserve
- Feedback text comes from the shared reason catalogue, not ad hoc strings.
