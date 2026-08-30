# T-096 — Rune palette with availability reasons

- **Phase:** 8 — Authoring UX
- **Depends on:** T-093, T-065, T-066
- **Requirements:** PA-UX-008, PA-UX-009, PA-RUNE-006

## Goal
Give the player a searchable, filterable palette of Runes grouped by understandable category, with clear reasons when one is unusable.

## Scope
- Present available Runes grouped by category, with search and filtering, driven by the registry rather than a fixed list.
- Show a known-but-currently-unusable Rune as unavailable with its reason: missing Skill, not owned, zero charges, or capacity restriction.
- Omit completely undiscovered Runes.
- Display remaining uses for limited-use Runes.

## Out of scope
- Parameter editing (T-097).

## Acceptance criteria
- [ ] The palette is populated from the registry, with categories and counts from data.
- [ ] Search and filtering work across categories.
- [ ] An unavailable Rune shows a specific reason.
- [ ] A limited-use Rune displays its remaining uses.
- [ ] Undiscovered Runes are absent.

## Verification
- Run the client and confirm grouping, search, an unavailable Rune with its reason, remaining-use display, and absence of undiscovered Runes.

## Invariants to preserve
- Representative content counts must not become hard-coded UI limits.
