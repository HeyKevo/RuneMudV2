# T-104 — Known-state inspection overlay

- **Phase:** 8 — Authoring UX
- **Depends on:** T-103, T-042, T-021
- **Requirements:** PA-UI-011, PA-MAP-003, PA-KNOW-001

## Goal
Provide an optional overlay showing exactly what the Character knows and what automation is currently doing about it.

## Scope
- Display current Tile bounds, known exits, known Entities, known Nodes, the current automation target, and planned movement or action.
- Source everything from the Known State facade, so the overlay cannot show unknown content.
- Keep it toggleable and non-destructive to normal play readability.
- Keep it visually and structurally distinct from any development omniscient diagnostic view.

## Out of scope
- The development trace panel (T-106).

## Acceptance criteria
- [ ] The overlay shows bounds, known exits, known Entities and Nodes, the current target, and planned movement or action.
- [ ] A concealed hostile present in the Tile does not appear.
- [ ] The overlay toggles cleanly and does not degrade normal readability.
- [ ] It is clearly distinguishable from the development omniscient view.

## Verification
- Run the client in a Tile containing a concealed hostile, with automation active; confirm the overlay shows the target and plan and omits the concealed hostile.

## Invariants to preserve
- Keep development-only omniscient diagnostics visually and structurally distinct from player and Rune information.
