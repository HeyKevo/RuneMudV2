# T-062 — Manual combat turn end-to-end

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061B, T-060A, T-033
- **Architecture contracts:** RM-ARC-007, RM-ARC-010, RM-ARC-012
- **Requirements:** PA-CORE-002, PA-COMBAT-026, PA-CTRL-002

## Goal
Make a complete combat encounter playable manually, with no Weave configured.

## Scope
- Wire manual input to combat: select movement destinations, choose actions and targets, split movement around actions, accept or decline reactions, and end the turn.
- Route every manual combat command through the shared action pipeline and its turn-authority check.
- Ensure the manual player and automation see the same set of legal choices.
- Ensure the player can complete an encounter start to finish manually, against non-player combatants that
  take and end their own turns through T-060A.
- Confirm no no-progress watchdog ends the human turn while the player is deciding (RM-ARC-019).
- Confirm a manual combat action taken while an automated combat decision holds the Combat Action claim
  triggers full takeover and leaves the player the remaining legal turn resources (RM-ARC-007).

## Out of scope
- Automated combat (T-089).

## Acceptance criteria
- [ ] A full encounter can be won manually with no Weave present.
- [ ] Non-player combatants take legal turns and end them; the encounter never stalls on their turn.
- [ ] An out-of-turn manual command is rejected with an authority reason.
- [ ] The human turn is never force-ended by no-progress protection.
- [ ] Movement can be split around an action within a single turn.
- [ ] A reaction can be accepted and declined manually.
- [ ] The legal choice set is identical to what automation would receive.

## Verification
- Run the client and complete an encounter manually against non-player combatants, exercising split movement,
  an ability, a reaction decision, and End Turn. Include an extended idle pause during the human turn and
  confirm nothing force-ends it. Record the exact result.

## Invariants to preserve
- Manual and automated combat choose from the same legal actions and resolve through the same rules.
