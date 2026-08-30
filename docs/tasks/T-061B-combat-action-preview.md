# T-061B — Combat action, target, LOS, and Reaction UI

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061A, T-055, T-056, T-059
- **Architecture contracts:** RM-ARC-013, RM-ARC-019
- **Requirements:** PA-UI-015, PA-UI-016, PA-UI-017, PA-COMBAT-021, PA-COMBAT-023

## Goal
Complete the manual combat interface: what an action costs, who it will hit, whether it is legal, and the
manual Reaction decision.

## Scope
- Show action cost, legal targets, range, and line-of-sight validity for the selected action.
- Render the target pattern and the expected affected entities where the Character can know them.
- Report an unavailable action with its reason rather than silently omitting it.
- Present the manual Reaction prompt with enough information to accept or decline, and honor its expiry.
- Show the manual Reaction prompt only when the Rune Set's Reaction ownership policy is Manual
  (RM-ARC-013); suppress it under Automatic Reactions while leaving Stop Automation reachable.
- Never end a manual turn or a manual Reaction decision through no-progress protection (RM-ARC-019).
- Disclose no concealed participant through targeting, patterns, or the Reaction prompt.

## Out of scope
- Automatic Reaction selection (T-090) and the ownership policy model (T-089A).
- Automated decision explanation (T-105).

## Acceptance criteria
- [ ] Cost, legal targets, range, and line-of-sight validity match the action layer's own checks.
- [ ] The target pattern preview matches the entities the action actually affects.
- [ ] An unavailable action shows its reason.
- [ ] Under Manual Reactions the prompt appears and supports an informed accept or decline.
- [ ] Under Automatic Reactions the manual prompt does not appear, and Stop Automation remains reachable.
- [ ] A pending manual Reaction decision is never force-resolved by no-progress protection.
- [ ] No preview or prompt discloses a concealed participant.

## Verification
- Client run with a concealed hostile present, once under each Reaction policy: compare every preview
  against the resolved outcome, accept and decline a Reaction under Manual, and confirm suppression under
  Automatic. Tests for preview/legality parity and prompt suppression.

## Invariants to preserve
- Manual and automated combat choose from the same legal actions.
- The player-facing UI must not reveal information the Character does not know.
