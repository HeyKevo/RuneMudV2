# T-039 — Eight-directional continuous movement presentation

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-037, T-014
- **Requirements:** PA-VIS-012, PA-VIS-002

## Goal
Present the Character moving fluidly in eight directions, driven by simulation state rather than owning it.

## Scope
- Implement directional sprite or animation selection from the simulation's movement and facing state.
- Ensure motion appears continuous rather than stepped.
- Render placeholder art acceptably while keeping the animation interface ready for final assets.
- Keep presentation strictly observational: the view must never be the source of position or facing truth.

## Out of scope
- Combat facing display (T-061).
- Final animation counts.

## Acceptance criteria
- [ ] Eight movement directions are visually distinguishable.
- [ ] Motion is continuous and reads smoothly.
- [ ] Disabling the presentation layer leaves simulation movement unchanged.

## Verification
- Run the client and move in all eight directions; run a movement test with no rendering to confirm independence.

## Invariants to preserve
- Sprites and animations must not become the sole source of gameplay truth.
