# T-093A — Simple rule list interaction and lifecycle

- **Phase:** 8 — Authoring UX
- **Depends on:** T-093, T-072A
- **Requirements:** PA-UX-001, PA-UX-002, PA-UX-003, PA-EDIT-001, PA-WEAVE-001

## Goal
Complete the Gambit-like builder: managing the list of rules and the Weaves that hold them, entirely in
plain language.

## Scope
- Support inserting, deleting, enabling, and disabling individual rules.
- Support drag or equivalent reordering, with the resulting priority taking effect deterministically.
- Support creating, naming, duplicating, enabling, disabling, and deleting Weaves from this screen.
- Render each completed row as a plain-language sentence, showing enable state and validation status.
- Reference every Weave and rule by stable ID from T-072A, while displaying names.
- Expose no internal IDs, type names, or code syntax anywhere in the surface.

## Out of scope
- The rule row's data binding and field model, owned by T-093.
- Progressive disclosure of advanced features (T-095) and parameter editing (T-097).
- Graph editing (T-098, T-098A, T-098B).
- Usability verification (T-102A).

## Acceptance criteria
- [ ] Rules can be inserted, deleted, enabled, disabled, and reordered from the list.
- [ ] Reordering changes runtime priority deterministically.
- [ ] Weave lifecycle operations are all available from this screen.
- [ ] Every row reads as a plain-language sentence with visible enable and validation state.
- [ ] Renaming a Weave leaves every reference to it intact.
- [ ] No internal ID, type name, or code syntax is visible.

## Verification
- Client run: build a multi-rule Weave, reorder it, disable a rule, duplicate the Weave, rename it, and
  confirm a caller still resolves and the runtime honors the new order.

## Invariants to preserve
- Common rules must not require wiring a freeform graph.
- All player-facing authoring happens inside the shipped game client.
