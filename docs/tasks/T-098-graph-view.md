# T-098 — In-game graph view

- **Phase:** 8 — Authoring UX
- **Depends on:** T-094, T-097
- **Requirements:** PA-UX-005, PA-UX-006, PA-EDIT-001

## Goal
Provide an in-game graph editor that shows and edits the same Weave the simple rule view represents.

## Scope
- Render the Weave's Runes, connections, branches, calls, and exits as an editable graph inside the game client.
- Support adding and removing Runes, creating and deleting connections, and setting the entry point.
- Keep the graph bound to the canonical model, so an edit in either view is visible in the other.
- Provide readable layout for a Weave of the complexity used by the starter examples.

## Out of scope
- Connection type enforcement (T-099).
- Undo and redo (T-101).

## Acceptance criteria
- [ ] A Weave authored in the rule view opens in the graph view showing the same behavior.
- [ ] Graph edits are reflected in the rule view where representable.
- [ ] The entry point is visible and settable.
- [ ] The editor is entirely inside the shipped client.

## Verification
- Run the client, author a rule simply, open it in the graph, edit it there, and confirm the change appears in the rule view and at runtime.

## Invariants to preserve
- Development-engine graph tools are not an acceptable player interface.
