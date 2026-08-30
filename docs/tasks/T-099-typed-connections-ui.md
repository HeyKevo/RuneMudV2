# T-099 — Typed connection enforcement in the graph editor

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098A, T-064
- **Requirements:** PA-UX-007, PA-VALID-002

## Goal
Stop invalid graph connections at the moment the player attempts them, using the same compatibility rules as validation.

## Scope
- Communicate each port's type visually.
- Prevent an incompatible connection and explain why.
- Highlight compatible targets while drawing a connection.
- Use T-064's compatibility service, never duplicate UI-side logic.

## Out of scope
- Structural validation beyond typing (T-100).

## Acceptance criteria
- [ ] Port types are visually communicated.
- [ ] Incompatible connections cannot be created and show a reason.
- [ ] Compatible targets are indicated.
- [ ] Editor and validator share one compatibility implementation.

## Verification
- Client run after T-098A: create valid and invalid connections and compare UI decisions with model validation tests.

## Invariants to preserve
- Connection legality has one source of truth.
