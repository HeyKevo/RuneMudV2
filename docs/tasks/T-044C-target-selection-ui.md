# T-044C — Noncombat target selection and inspection

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-043, T-021, T-033
- **Requirements:** PA-UI-003, PA-UI-005, PA-KNOW-002, PA-CTRL-002

## Goal
Own the player-facing interaction that T-033 assumes: choosing which known thing to act on when a Tile
holds several.

## Scope
- Provide selection and cycling among known nearby interactables: Entities, Nodes, Items, and containers.
- Draw candidates exclusively from the Known State facade, so unperceived content is never selectable.
- Display the currently selected target unambiguously, with its known properties only.
- Feed the selected target into manual interaction, gather, open and loot, and item use as target context.
- Clear or re-resolve the selection when the target leaves Known State, with visible feedback.
- Remain usable in a crowded Tile with several candidates at similar distance.

## Out of scope
- Combat target and shape previews (T-061B).
- Selector Runes (T-069) and automated target context (T-082).

## Acceptance criteria
- [ ] The player can select and cycle among known interactables in a crowded Tile.
- [ ] The selected target is clearly displayed and its identity is unambiguous.
- [ ] Concealed or unperceived content never appears as a candidate.
- [ ] A target lost from Known State clears or re-resolves with visible feedback.
- [ ] Manual interactions use the selected target as their target context.

## Verification
- Client run: enter a Tile with two Nodes and two Entities including one concealed, cycle targets, confirm
  the concealed one is absent, act on a selected target, then remove it and confirm the feedback.

## Invariants to preserve
- Manual interaction targets come from Known State only.
- The UI must not reveal information the Character does not know.
