# T-035 — Fixed orthographic camera, follow, and zoom

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-014, T-002
- **Requirements:** PA-VIS-001, PA-VIS-003, PA-VIS-004, PA-VIS-011

## Goal
Establish the fixed camera rig every environment in the game will use.

## Scope
- Configure an orthographic camera with a fixed high-angle three-quarter top-down presentation.
- Follow the Character within the current Tile.
- Allow player-controlled zoom within sensible limits.
- Prohibit camera rotation and perspective scaling, structurally where possible.
- Apply the same rig to towns, wilderness, interiors, caves, dungeons, ruins, and Seals.

## Out of scope
- Art assets, which may remain placeholder.
- Transition effects between Tiles.

## Acceptance criteria
- [ ] The camera is orthographic, never rotates, and applies no perspective scaling.
- [ ] The camera follows the Character and supports clamped player zoom.
- [ ] One camera configuration serves every environment type.

## Verification
- Run the client and confirm follow, zoom limits, and absence of rotation across at least two visually different Tiles.

## Invariants to preserve
- The same camera and rendering rules apply everywhere, including Seals.
