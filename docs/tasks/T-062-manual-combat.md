# T-062 — Manual combat turn end-to-end

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061B, T-060A, T-044C, T-047B
- **Architecture contracts:** RM-ARC-007, RM-ARC-010, RM-ARC-012, RM-ARC-013, RM-ARC-019, RM-ARC-025
- **Requirements:** PA-CORE-002, PA-COMBAT-003, PA-COMBAT-026, PA-CTRL-002

## Goal
Make a complete encounter playable manually from normal exploration UI with no Weave or Rune Set configured.

## Scope
- Start combat by selecting a known hostile and invoking the shared Engage action; use no debug command.
- Support manual movement, actions/targets, split movement, Manual Reactions, and End Turn through the shared action pipeline.
- Use T-059A's Manual Reaction default when automation is Off/no Rune Set exists.
- Ensure non-player combatants take and end turns through T-060A.
- Expose the same legal choices automation later consumes.
- Accept one ordinary manual command issued outside the Character's turn as deferred intent under T-047B. Verify it does not execute or reserve costs early, then executes or cancels after revalidation at the Character's turn.
- Keep a human turn and Manual Reaction prompt open indefinitely until the player acts.

## Out of scope
- Automated combat decisions (T-089).
- Manual takeover from active automation (T-092).

## Acceptance criteria
- [ ] A full encounter can be initiated and won manually with no Weave/Rune Set and no debug command.
- [ ] Non-player combatants take legal turns and end them.
- [ ] An out-of-turn ordinary manual command is visibly deferred, may be replaced/cancelled, and executes only after legal turn-start revalidation.
- [ ] Split movement, an Ability, Manual Reaction accept/decline, and End Turn work.
- [ ] The human turn and prompt never auto-expire through no-progress protection.
- [ ] The legal-choice source is the same one later used by automation.

## Verification
- Client run from exploration target selection through encounter conclusion, including deferred/replaced/cancelled out-of-turn intents and an extended idle human turn; record exact results.

## Invariants to preserve
- Full manual play remains subject to turn-based legality.
