# T-061B — Combat action, target, LOS, and Reaction UI

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061A, T-055, T-056, T-059A, T-047B
- **Architecture contracts:** RM-ARC-013, RM-ARC-019, RM-ARC-025
- **Requirements:** PA-UI-015, PA-UI-016, PA-UI-017, PA-COMBAT-021, PA-COMBAT-023

## Goal
Complete the manual combat interface for action legality, spatial preview, and Manual Reaction decisions.

## Scope
- Show action costs, legal targets, range, LOS, and facing validity using the action layer's own queries.
- Render target patterns and expected known affected Entities.
- Show unavailable actions with their reasons.
- Present a Manual Reaction prompt with accept/decline and expiry information only when T-059A routes the opportunity to Manual.
- Suppress the prompt when routed Automatic while keeping Stop Automation reachable.
- With automation Off or no valid Rune Set, rely on T-059A's Manual default.
- Never resolve a human turn or Manual Reaction through no-progress protection.
- When the Character does not own the turn, allow one ordinary action to be selected as a pending manual intent; show it distinctly as queued, support replace/cancel, and reserve no displayed AP/resource.
- At turn start, show revalidation/execution or the exact cancellation reason.
- Never reveal concealed participants.

## Out of scope
- Automatic Reaction selection (T-090).
- Rune Set integration of the mode (T-089A).
- Automated decision explanation (T-105).

## Acceptance criteria
- [ ] UI legality/cost/target/LOS/facing matches the shared action checks.
- [ ] Pattern preview matches actual resolution for known targets.
- [ ] Unavailable actions show the exact reason.
- [ ] Fully manual combat with no Rune Set receives the Manual Reaction prompt.
- [ ] Manual-routed opportunities can be accepted or declined; Automatic-routed opportunities show no manual prompt.
- [ ] Out-of-turn ordinary selection shows one pending intent that can be replaced or cancelled and consumes/reserves nothing.
- [ ] Turn-start revalidation/execution or cancellation is visible.
- [ ] Stop Automation remains reachable and concealed participants remain undisclosed.
- [ ] Manual Reaction decisions never auto-expire through no-progress protection.

## Verification
- Client run with automation Off, Manual mode, Automatic mode, a queued/replaced/cancelled ordinary command, turn-start revalidation, and a concealed participant; compare preview to resolution and exercise accept/decline.

## Invariants to preserve
- The UI consumes the same legal-action and opportunity-routing results as the runtime.
