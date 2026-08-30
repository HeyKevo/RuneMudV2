# T-061 — Combat UI

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-060, T-048, T-041
- **Requirements:** PA-UI-012, PA-UI-013, PA-UI-014, PA-UI-015, PA-UI-016, PA-UI-017

## Goal
Present everything a player needs to take a tactical turn manually, without revealing anything the Character does not know.

## Scope
- Display the known initiative order, the current actor, and upcoming known actors, omitting concealed participants.
- Display the current combatant's remaining Action Points and Movement Allowance.
- Provide a movement preview showing legal reachable area, selected path, remaining allowance, collision restrictions, and destination facing.
- Provide an action and target preview showing cost, legal targets, range, line-of-sight validity, target pattern, and expected affected entities where knowable.
- Make facing visually readable for all combatants.
- Prompt clearly when a manual Reaction is available, with enough information to accept or decline.

## Out of scope
- Automated turn explanation (T-105).

## Acceptance criteria
- [ ] The initiative display never discloses a concealed participant.
- [ ] Action Points and Movement Allowance are visible and update during the turn.
- [ ] Movement and action previews match what the simulation will actually permit.
- [ ] The reaction prompt allows an informed accept or decline.

## Verification
- Run the client through a full combat turn with a concealed hostile present; compare each preview against the resolved outcome.

## Invariants to preserve
- The player-facing initiative display must not reveal information the Character does not know.
