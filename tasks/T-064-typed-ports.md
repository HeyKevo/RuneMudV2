# T-064 — Typed ports and value model

- **Phase:** 6 — Rune content model
- **Depends on:** T-063
- **Requirements:** PA-UX-007, PA-VALID-002, PA-EXEC-006

## Goal
Give Runes a type system for their inputs and outputs, so invalid connections can be rejected at authoring time and evaluation stays predictable.

## Scope
- Define the value types the pre-alpha needs: number, percent, boolean, entity reference from a selector, entity set, node reference, item reference, direction, action result, and a Weave reference.
- Define port compatibility rules, including any permitted widening such as number to percent-comparable.
- Provide a compatibility check usable by both the graph editor and structural validation.
- Keep the type set extensible so new types do not require changing the checker.

## Out of scope
- Editor presentation of types (T-099).

## Acceptance criteria
- [ ] Every Rune input and output declares a type.
- [ ] An incompatible connection is rejected with a specific reason.
- [ ] A new value type can be added without modifying the compatibility checker.
- [ ] The same check backs the editor and structural validation.

## Verification
- Tests: compatible and incompatible pairs, new-type addition, and shared use by editor and validation.

## Invariants to preserve
- Graph connections must communicate compatible types and prevent invalid connections.
