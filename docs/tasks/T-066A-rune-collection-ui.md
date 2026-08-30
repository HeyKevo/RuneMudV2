# T-066A — Rune collection and charge UI

- **Phase:** 6 — Rune content model
- **Depends on:** T-066, T-044B
- **Requirements:** PA-RUNE-005, PA-RUNE-006, PA-RUNE-007, PA-UI-002

## Goal
Let the player see which Runes they own, which they cannot use yet and why, and how many charges remain,
without opening the Weave editor or a debug interface.

## Scope
- List owned and unlocked Runes with their category and acquisition source.
- Show a Rune that is owned but currently unavailable, with the specific availability reason.
- Show remaining charges for limited-use Runes and mark a Rune at zero charges distinctly from an unowned
  Rune.
- Drive categories, filters, and counts from the Rune registry rather than fixed lists.
- Keep this a collection and status screen only.

## Out of scope
- The Weave authoring palette (T-096), which is a different surface with a different purpose.
- Rune parameter editing (T-097).
- Rune Set loadout management (T-102).

## Acceptance criteria
- [ ] Owned and unlocked Runes are inspectable in the shipped client with their acquisition source.
- [ ] An unavailable Rune shows a specific reason rather than simply being absent.
- [ ] Remaining charges are visible, and zero charges reads differently from not owned.
- [ ] Registering a new Rune definition or category requires no UI code change.
- [ ] The screen exposes no unowned Rune as authorable.

## Verification
- Client run: obtain a limited-use Rune, spend charges to zero, and confirm the count, the zero state, and
  the availability reason each display correctly. Tests for registry-driven categories.

## Invariants to preserve
- A Weave cannot author with a Rune the Character does not own or unlock.
- UI categories and counts come from registries, not fixed counts.
