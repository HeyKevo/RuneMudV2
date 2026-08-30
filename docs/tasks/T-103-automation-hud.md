# T-103 — Automation status HUD and stop control

- **Phase:** 8 — Authoring UX
- **Depends on:** T-102, T-079, T-041
- **Requirements:** PA-UI-007, PA-UI-008, PA-UI-009, PA-UI-010, PA-CTRL-004

## Goal
Make automation state and current behavior legible during play, with stop always one action away.

## Scope
- Always display whether automation is Off or Active.
- Display the selected Rune Set name while automation is active.
- Display the current Focus, active Reflex, active Routine, selected rule, current action, and most recent result at a readable summary level.
- Provide immediate, always-accessible access to Stop Automation.
- Keep this a summary, not a raw trace dump.

## Out of scope
- The full development trace panel (T-106).

## Acceptance criteria
- [ ] Automation state is always visible.
- [ ] The selected Rune Set name is shown while active.
- [ ] Current Focus, Reflex, Routine, rule, action, and last result are visible and update live.
- [ ] Stop Automation is always immediately accessible and takes effect at once.

## Verification
- Run the client with a full automation configuration and confirm each field updates, then stop automation from the HUD mid-behavior.

## Invariants to preserve
- Automation information must support play without turning the default game view into a programming console.
