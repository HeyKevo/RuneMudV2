# T-098A — Graph node and connection editing

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098
- **Requirements:** PA-UX-005, PA-UX-006, PA-EDIT-001

## Goal
Make the graph view editable, on the same canonical model the rule view uses.

## Scope
- Support adding and removing Rune nodes on the canvas.
- Support creating and deleting connections between typed ports.
- Support viewing and setting the Weave's single entry point.
- Provide the interaction behavior the base canvas does not own: node selection, movement, and connection
  manipulation.
- Apply every edit to the canonical Weave model, never to a second representation.

## Out of scope
- Canvas rendering, selection, pan, and zoom, owned by T-098.
- Typed connection enforcement (T-099).
- Live synchronization with the rule view (T-098B).
- Undo and redo (T-101).

## Acceptance criteria
- [ ] Runes can be added and removed on the canvas.
- [ ] Connections can be created and deleted between ports.
- [ ] The entry point is visible and settable, and exactly one exists.
- [ ] Every edit mutates the canonical model directly, verified at the model level.
- [ ] The editor runs entirely inside the shipped client.

## Verification
- Client run: add a Rune, connect it, move the entry point, delete a connection, and confirm each change at
  the canonical model level. Tests for model mutation and single-entry enforcement.

## Invariants to preserve
- One canonical behavior representation for both editors; never a second scripting engine.
- Development-engine graph tools are not an acceptable player interface.
