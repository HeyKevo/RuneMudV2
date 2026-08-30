# T-101 — Non-destructive editing tools

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098B, T-093A, T-072A
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-EDIT-005, PA-EDIT-002, PA-WEAVE-001

## Goal
Make the editor safe to experiment in: undo, redo, duplication, and confirmation before destructive deletion.

## Scope
- Implement undo and redo across rule-view and graph-view edits, over the canonical model so both views stay consistent.
- Implement duplication of a rule, a Weave, and a Rune Set.
- Block deletion of a Weave that is referenced by another Weave or Rune Set. In pre-alpha this is a block, not
  a confirmation: the user must remove the references first (RM-ARC-009).
- List every referring Rune Set and Weave when a deletion is blocked, so the user can find and remove them.
- Never allow a confirmation to leave a dangling reference behind.
- Allow saved Weaves to be opened and edited at any time.

## Out of scope
- The combat snapshot boundary (T-091).

## Acceptance criteria
- [ ] Undo and redo work across both views and restore the same canonical state.
- [ ] Rules, Weaves, and Rune Sets can be duplicated.
- [ ] Deleting a referenced Weave is blocked, not merely confirmed.
- [ ] Every referring Rune Set and Weave is listed when deletion is blocked.
- [ ] Deletion succeeds once the last reference is removed.
- [ ] No path exists by which a deletion leaves a dangling reference.
- [ ] Any saved Weave can be opened and edited.

## Verification
- Run the client and exercise undo and redo across both views, duplicate each object kind, attempt to delete
  a referenced Routine and confirm the block plus the referrer list, then remove the references and confirm
  the deletion proceeds. Test that no code path can produce a dangling reference.

## Invariants to preserve
- The editor must support undo, redo, and duplication, and must never permit a silent dangling reference.
- Deletion of a referenced Weave is blocked in pre-alpha until its referrers are removed.
