# T-040 — Lighting and particle support subset

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-036
- **Requirements:** PA-VIS-010, PA-VIS-011

## Goal
Prove the rendering stack supports modern 2D lighting and particles, using a limited representative subset.

## Scope
- Enable ambient shading plus at least one dynamic light source such as a torch or spell light.
- Enable at least one particle effect usable for an ability or an environmental element.
- Support contact or directional shadowing at a representative level.
- Keep the setup compatible with later day/night variation without committing to it now.

## Out of scope
- A full lighting art pass or final effect catalogue.

## Acceptance criteria
- [ ] Ambient lighting plus one dynamic light render correctly in at least one Tile.
- [ ] One particle effect plays and is visible.
- [ ] Lighting does not break pixel-art crispness or depth sorting.

## Verification
- Run the client in a lit Tile and confirm the light, a shadow or contact effect, and the particle effect.

## Invariants to preserve
- The pre-alpha subset must not foreclose later day/night and richer lighting work.
