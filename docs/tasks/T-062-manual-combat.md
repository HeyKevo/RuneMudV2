# T-062 — Manual combat turn end-to-end

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061, T-033
- **Requirements:** PA-CORE-002, PA-COMBAT-026, PA-CTRL-002

## Goal
Make a complete combat encounter playable manually, with no Weave configured.

## Scope
- Wire manual input to combat: select movement destinations, choose actions and targets, split movement around actions, accept or decline reactions, and end the turn.
- Route every manual combat command through the shared action pipeline.
- Ensure the manual player and automation see the same set of legal choices.
- Ensure the player can complete an encounter start to finish manually.

## Out of scope
- Automated combat (T-089).

## Acceptance criteria
- [ ] A full encounter can be won manually with no Weave present.
- [ ] Movement can be split around an action within a single turn.
- [ ] A reaction can be accepted and declined manually.
- [ ] The legal choice set is identical to what automation would receive.

## Verification
- Run the client and complete an encounter manually, exercising split movement, an ability, a reaction decision, and End Turn.

## Invariants to preserve
- Manual and automated combat choose from the same legal actions and resolve through the same rules.
