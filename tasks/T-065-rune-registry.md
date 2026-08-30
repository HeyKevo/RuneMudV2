# T-065 — Rune registry and extensibility

- **Phase:** 6 — Rune content model
- **Depends on:** T-064
- **Requirements:** PA-RUNE-002, PA-UX-008, PA-CORE-006

## Goal
Register Rune definitions as content and expose the queries the palette, validation, and runtime all need.

## Scope
- Register Rune definitions through the content registry from T-006.
- Provide queries by category, by search text, and by current availability for the palette.
- Provide resolution from a saved Weave's Rune reference back to its definition, including a clear error when a definition is missing.
- Group Runes by understandable player-facing categories driven by data rather than a fixed list.

## Out of scope
- Availability rules themselves (T-066).
- Palette UI (T-096).

## Acceptance criteria
- [ ] Runes are queryable by category and by search text.
- [ ] Player-facing grouping comes from data, not a hard-coded list.
- [ ] A missing Rune definition referenced by a saved Weave produces a clear error rather than a silent failure.

## Verification
- Tests: category and search queries, data-driven grouping, and missing-definition error.

## Invariants to preserve
- UI categories, filters, and counts are driven by registries and data.
