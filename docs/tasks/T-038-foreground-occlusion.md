# T-038 — Foreground occlusion handling

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-037
- **Requirements:** PA-VIS-009, PA-UI-001

## Goal
Keep the Character and critical gameplay information visible when moving under roofs, canopies, arches, and cave overhangs.

## Scope
- Implement an occlusion response for foreground art: fade, hide, cut away, or an equivalent.
- Trigger it from the Character's position relative to authored foreground regions.
- Ensure the response never hides information the player needs, and never reveals content the Character does not know.

## Out of scope
- Final art authoring of foreground layers.

## Acceptance criteria
- [ ] Moving beneath a roof or canopy preserves visibility of the Character.
- [ ] The effect resolves cleanly on exit with no stuck state.
- [ ] Occlusion handling reveals no unknown world content.

## Verification
- Run the client and move under at least one roof or canopy region in both directions.

## Invariants to preserve
- Broken readability or misleading state presentation is not acceptable, even with placeholder art.
