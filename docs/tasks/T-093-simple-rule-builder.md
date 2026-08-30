# T-093 — Simple ordered rule builder

- **Phase:** 8 — Authoring UX
- **Depends on:** T-072, T-078
- **Requirements:** PA-UX-001, PA-UX-002, PA-UX-003, PA-EDIT-001, PA-CORE-004

## Goal
Build the default in-game authoring experience: an ordered list of readable condition-to-action rules, as simple as a Final Fantasy XII Gambit.

## Scope
- Implement a rule row reading approximately as subject or trigger, condition, value, then action or Routine.
- Present rules as a reorderable priority list showing enable state and validation status per row.
- Support creating, naming, editing, duplicating, enabling, disabling, and deleting Weaves from this screen.
- Cover the specification's example rules without any wire-drawing: health below a percent to Heal, adjacent hostile count at least two to Whirlwind, Node Type equals Iron to call Mine Target, hostile detected to call Standard Combat.
- Keep everything inside the shipped game client.

## Out of scope
- Graph editing (T-098) and advanced disclosure (T-095).

## Acceptance criteria
- [ ] A player can author each example rule without opening a graph.
- [ ] Rules display as a reorderable priority list with enable state and validation status.
- [ ] Reordering changes runtime priority deterministically.
- [ ] All authoring happens in the game client, never in an engine editor.

## Verification
- Run the client and author each example rule, reorder them, and confirm the runtime honors the new order.

## Invariants to preserve
- Common rules must not require wiring a freeform graph.
