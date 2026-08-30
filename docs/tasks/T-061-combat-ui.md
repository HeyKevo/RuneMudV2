# T-061 — Combat UI

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-060A, T-048, T-041
- **Architecture contracts:** RM-ARC-010
- **Requirements:** PA-UI-012, PA-UI-013, PA-UI-014, PA-UI-015, PA-UI-016, PA-UI-017

## Goal
Present the encounter's turn state: who is acting, in what order, and with what resources. Movement preview
is owned by T-061A, and action, target, line-of-sight, and Reaction presentation by T-061B.

## Scope
- Display the known initiative order, the current actor, and upcoming known actors, omitting concealed participants.
- Display the current combatant's remaining Action Points and Movement Allowance, updating as they are spent.
- Make facing visually readable for all combatants.
- Source the current actor from the encounter's turn authority (T-047A), so the display cannot disagree with
  who may legally act.

## Out of scope
- Movement path and reachable-area preview (T-061A).
- Action, target, shape, line-of-sight preview and the manual Reaction prompt (T-061B).
- Automated turn explanation (T-105).

## Acceptance criteria
- [ ] The initiative display never discloses a concealed participant.
- [ ] Action Points and Movement Allowance are visible and update during the turn.
- [ ] The displayed current actor always matches the encounter's turn authority.
- [ ] Facing is readable for every known combatant.

## Verification
- Run the client through a full combat turn with a concealed hostile present; confirm the initiative strip
  omits it, that the current actor tracks turn authority through several turns, and that resource displays
  match the simulation.

## Invariants to preserve
- The player-facing initiative display must not reveal information the Character does not know.
