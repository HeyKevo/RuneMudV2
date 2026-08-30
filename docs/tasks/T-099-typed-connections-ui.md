# T-099 — Typed connection enforcement in the graph editor

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098, T-064
- **Requirements:** PA-UX-007, PA-VALID-002

## Goal
Stop invalid graph connections at the moment the player attempts them, using the same type rules validation uses.

## Scope
- Communicate each port's type visually.
- Prevent an incompatible connection from being created, and explain why.
- Highlight compatible targets while a connection is being drawn.
- Use the T-064 compatibility check, never a duplicate UI-side rule set.

## Out of scope
- Structural validation beyond connection typing (T-100).

## Acceptance criteria
- [ ] Port types are visually communicated.
- [ ] An incompatible connection cannot be created and the reason is shown.
- [ ] Compatible targets are indicated during connection.
- [ ] The editor and validation share one compatibility implementation.

## Verification
- Run the client and attempt an incompatible connection; confirm rejection and reason. Test that editor and validation agree on the same pair.

## Invariants to preserve
- Graph connections must communicate compatible input and output types and prevent invalid connections.
