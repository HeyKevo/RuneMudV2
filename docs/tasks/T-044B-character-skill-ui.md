# T-044B — Character and Skill UI

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-044A, T-026
- **Requirements:** PA-UI-001, PA-UI-002, PA-SKILL-001, PA-SKILL-002

## Goal
Let the player inspect Character statistics and Skill progression in the shipped client.

## Scope
- Display current health, ability resources, and the open statistic set from T-018 without assuming a
  closed Attribute catalogue.
- Display each Skill with its current progression state and recent gain.
- Drive the display from the registry and the open statistic container so new statistics and Skills appear
  without UI changes.
- Show nothing the Character does not legitimately know.

## Out of scope
- Rune ownership, unlock sources, and charges (T-066A), because the Rune ownership model does not exist
  yet at this point in the queue.
- Session metrics (T-125).

## Acceptance criteria
- [ ] Character statistics and every Skill's progression are inspectable in the shipped client.
- [ ] Adding a new statistic or Skill definition requires no UI code change.
- [ ] The screen exposes no omniscient or unknown world state.
- [ ] Progression gained through automation and through manual play displays identically.

## Verification
- Client run: gain Skill experience manually and under automation, confirm both appear. Test that a newly
  registered statistic and Skill render without code changes.

## Invariants to preserve
- Do not assume the current Attribute or Sub-Attribute list is complete or final.
- Development omniscient state never leaks into player-facing screens.
