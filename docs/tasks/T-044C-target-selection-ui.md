# T-044C — Noncombat target selection, inspection, and Engage control

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-043, T-021, T-033
- **Requirements:** PA-UI-003, PA-UI-005, PA-KNOW-002, PA-CTRL-002, PA-COMBAT-003

## Goal
Let the player choose which known thing to inspect or act on in a crowded Tile, including starting combat through the normal Engage action.

## Scope
- Provide selection/cycling among known nearby Entities, Nodes, Items, and containers.
- Draw candidates only from Known State and show only known properties.
- Feed the selected target into manual interaction, Gather, Open/Loot, Item use, and Engage.
- Present an Engage/Attack command for a selected legally engageable Entity; invoke T-032A rather than directly creating an encounter or applying damage.
- Clear or re-resolve selection when the target leaves Known State, with visible feedback.
- Remain usable in a crowded Tile.

## Out of scope
- Combat target and shape previews (T-061B).
- Automated selectors (T-069/T-082).
- Final policy for attacking non-hostile Entities.

## Acceptance criteria
- [ ] The player can select and cycle among known candidates in a crowded Tile.
- [ ] Concealed/unperceived content never appears.
- [ ] Lost targets clear or re-resolve visibly.
- [ ] Manual interactions receive the selected target.
- [ ] Engaging a selected known hostile submits the shared Engage action and emits combat intent; no debug command is required.

## Verification
- Client run with multiple candidates and one concealed Entity: cycle, interact, lose a target, then Engage a known hostile and confirm the shared-action trace.

## Invariants to preserve
- Player-facing target selection reveals only Character-known information.
