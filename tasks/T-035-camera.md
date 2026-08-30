# T-035 — Fixed orthographic camera, follow, zoom, and small-Tile framing

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-014, T-002
- **Requirements:** PA-VIS-001, PA-VIS-003, PA-VIS-004, PA-VIS-011

## Goal
Establish the fixed camera rig used across every environment, including Tiles smaller than the viewport.

## Scope
- Configure a fixed high-angle three-quarter orthographic camera.
- Follow the Character within the current Tile and allow clamped player zoom.
- Prohibit camera rotation and perspective scaling.
- Apply one rig across towns, wilderness, interiors, caves, dungeons, ruins, and Seals.
- Clamp the camera to the current Tile's presentation bounds.
- When a Tile is smaller than the viewport, center/frame the Tile rather than exposing another Tile scene; fill outside space with an art-neutral mask/background owned by presentation.
- Keep zoom limits coherent on very small rooms and very large arenas.

## Out of scope
- Final art assets.
- Tile transition effects.

## Acceptance criteria
- [ ] The camera is orthographic, never rotates, and uses no perspective scaling.
- [ ] Follow and zoom remain clamped to the current Tile.
- [ ] A very small Tile is framed cleanly without showing neighboring Tile content or invalid world space.
- [ ] A large arena supports the same rig and zoom rules.
- [ ] One camera configuration serves every environment type.

## Verification
- Client run in a tiny room and a large arena: verify framing, mask/background, follow, zoom limits, and no exposure of another Tile scene.

## Invariants to preserve
- The same camera and rendering rules apply everywhere.
