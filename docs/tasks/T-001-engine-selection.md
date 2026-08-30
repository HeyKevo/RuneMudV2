# T-001 — Engine selection and technical decision record

- **Phase:** 0 — Project foundation
- **Depends on:** none
- **Requirements:** PA-CORE-007, PA-CORE-006, PA-VIS-001, PA-VIS-003, PA-VIS-007, PA-VIS-008, PA-VIS-009, PA-VIS-010

## Goal
Choose the engine/runtime that will host the pre-alpha and record the decision so every later task can assume it.

## Scope
- Evaluate candidate engines against the hard constraints: standalone desktop client (not browser-only), high-detail 2D pixel art, fixed orthographic camera, Y-depth sorting, collision independent of sprites, foreground occlusion, 2D lighting/particles, and headless-testable domain code.
- Select one engine and record the rationale, the rejected alternatives, and the risks accepted.
- Establish the decision-document format the repository will use for consequential technical decisions (for example `docs/decisions/`) and write this first record in it.

## Out of scope
- Any gameplay code.
- Final platform list, input scheme, or store packaging (deferred by specification section 21).

## Acceptance criteria
- [ ] A decision record exists naming the engine, language, and minimum version.
- [ ] The record shows how the engine satisfies PA-CORE-007 and each listed PA-VIS requirement.
- [ ] The record states how simulation logic will remain runnable without rendering.
- [ ] The decision-record format is documented so later tasks add records without inventing a new convention.

## Verification
- Review only. No tests exist yet.

## Invariants to preserve
- The engine choice must not force gameplay logic to live in scenes, prefabs, or UI widgets.
