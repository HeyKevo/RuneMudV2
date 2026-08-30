# T-093 — Simple ordered rule builder

- **Phase:** 8 — Authoring UX
- **Depends on:** T-072, T-078
- **Requirements:** PA-UX-001, PA-UX-002, PA-UX-003, PA-EDIT-001, PA-CORE-004

## Goal
Own the Gambit-like rule row itself: its fields, its binding to the canonical model, and its plain-language
rendering. List management and Weave lifecycle are owned by T-093A.

## Scope
- Implement a rule row reading approximately as subject or trigger, condition, value, then action or Routine.
- Bind each field to the canonical Weave model, so a row is a view of the real behavior and not a parallel
  representation.
- Render the completed row as a plain-language sentence.
- Cover the specification's example rules without any wire-drawing: health below a percent to Heal, adjacent
  hostile count at least two to Whirlwind, Node Type equals Iron to call Mine Target, hostile detected to Engage Nearest Known Hostile, and Combat Turn Started to call Standard Combat.
- Meet these accessibility constraints, which are requirements rather than aspirations:
  - no wires, ports, or graph knowledge for common rules;
  - no internal IDs, type names, or code syntax exposed anywhere in the surface;
  - each field filters the next field to the choices that remain valid;
  - the completed row reads as a plain-language sentence;
  - an unavailable choice explains why rather than being silently absent;
  - Advanced View is never required to author a starter Weave.
- Keep everything inside the shipped game client.

## Out of scope
- Rule insertion, deletion, enable/disable, reordering, and Weave lifecycle (T-093A).
- Graph editing (T-098, T-098A, T-098B) and advanced disclosure (T-095).
- Usability verification with a real tester (T-102A).

## Acceptance criteria
- [ ] A player can author each example rule without opening a graph.
- [ ] Each field filters the next to valid choices only.
- [ ] An unavailable choice is shown with its reason rather than omitted.
- [ ] No internal ID, type name, or code syntax appears anywhere in the surface.
- [ ] A completed row reads as a plain-language sentence.
- [ ] Each row is a view of the canonical model, verified at the model level.
- [ ] All authoring happens in the game client, never in an engine editor.

## Verification
- Run the client and author each example rule, confirming field filtering, unavailable-choice reasons, and
  plain-language rendering, and confirm each maps to the expected canonical model. Independent usability
  validation is owned by T-102A and must not be claimed here.

## Invariants to preserve
- Common rules must not require wiring a freeform graph.
- Technical authorability alone does not satisfy the Gambit-accessibility objective.
