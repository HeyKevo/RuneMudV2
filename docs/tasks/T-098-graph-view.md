# T-098 — In-game graph view

- **Phase:** 8 — Authoring UX
- **Depends on:** T-094, T-097
- **Requirements:** PA-UX-005, PA-UX-006, PA-EDIT-001

## Goal
Provide the in-game graph canvas that renders the same Weave the simple rule view represents. Editing is
owned by T-098A and view synchronization by T-098B.

## Scope
- Render the Weave's Runes, connections, branches, calls, and exits as a graph inside the game client.
- Support canvas interaction: selection, panning, and zooming.
- Read the graph directly from the canonical model, so there is no second representation to keep in step.
- Provide readable layout for a Weave of the complexity used by the starter examples.

## Out of scope
- Node and connection editing and entry-point editing (T-098A).
- Live synchronization and advanced-only detection (T-098B).
- Connection type enforcement (T-099).
- Undo and redo (T-101).

## Acceptance criteria
- [ ] A Weave authored in the rule view opens in the graph view showing the same behavior.
- [ ] Selection, panning, and zooming work on a starter-complexity Weave.
- [ ] The canvas reads from the canonical model, with no parallel graph representation.
- [ ] The entry point is visible on the canvas.
- [ ] The editor is entirely inside the shipped client.

## Verification
- Run the client, author a rule simply, open it in the graph, and confirm the rendered graph matches the
  canonical model. Editing and synchronization are verified in T-098A and T-098B.

## Invariants to preserve
- Development-engine graph tools are not an acceptable player interface.
