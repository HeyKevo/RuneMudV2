# T-101 — Non-destructive editing tools

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098, T-093
- **Requirements:** PA-EDIT-005, PA-EDIT-002, PA-WEAVE-001

## Goal
Make the editor safe to experiment in: undo, redo, duplication, and confirmation before destructive deletion.

## Scope
- Implement undo and redo across rule-view and graph-view edits, over the canonical model so both views stay consistent.
- Implement duplication of a rule, a Weave, and a Rune Set.
- Require confirmation before deleting content that is referenced by another Weave or Rune Set, naming what references it.
- Allow saved Weaves to be opened and edited at any time.

## Out of scope
- The combat snapshot boundary (T-091).

## Acceptance criteria
- [ ] Undo and redo work across both views and restore the same canonical state.
- [ ] Rules, Weaves, and Rune Sets can be duplicated.
- [ ] Deleting a referenced Weave requires confirmation and names its referrers.
- [ ] Any saved Weave can be opened and edited.

## Verification
- Run the client and exercise undo and redo across both views, duplicate each object kind, and attempt to delete a referenced Routine.

## Invariants to preserve
- The editor must support undo, redo, duplication, and confirmation before destructive deletion.
