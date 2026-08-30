# T-098B — Graph and rule synchronization

- **Phase:** 8 — Authoring UX
- **Depends on:** T-098A, T-094
- **Requirements:** PA-UX-005, PA-UX-006, PA-EDIT-001, PA-CORE-004

## Goal
Keep the simple and advanced views showing the same behavior, and make it obvious when a Weave has grown
past what the simple view can represent.

## Scope
- Synchronize both views live against the canonical model, so an edit in either is immediately visible in
  the other where representable.
- Detect and mark a Weave that has become advanced-only, explaining which construct exceeds the rule view.
- Guarantee no data loss when switching views in either direction, including for advanced-only Weaves.
- Keep an advanced-only Weave fully usable, saveable, and runnable.

## Out of scope
- Node and connection editing itself (T-098A).
- Round-trip equivalence of the canonical model for simple rules, owned by T-094.

## Acceptance criteria
- [ ] An edit in either view appears in the other where representable, without a reload.
- [ ] An advanced-only Weave is detected and the reason is stated in plain language.
- [ ] Switching views loses no data in either direction, including for advanced-only Weaves.
- [ ] An advanced-only Weave still saves, validates, and runs.

## Verification
- Client run: author simply, edit in the graph, confirm the rule view updates, add an advanced-only
  construct, confirm the detection message, switch views repeatedly, and confirm nothing is lost.

## Invariants to preserve
- The simple rule view and the graph view represent one behavior model.
- Progressive disclosure must not hide behavior the player already authored.
