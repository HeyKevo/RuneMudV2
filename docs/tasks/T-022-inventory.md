# T-022 — Inventory and stackable resources

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-018, T-006, T-020A
- **Architecture contracts:** RM-ARC-003, RM-ARC-004
- **Requirements:** PA-ITEM-001, PA-ITEM-002

## Goal
Give the Character an inventory holding stackable resources, equipment, ordinary Items, and Rune Items or charges, with current-state queries suitable for Rune conditions.

## Scope
- Define Item definitions and inventory stacks over the content registry.
- Implement add, remove, and quantity queries with clear failure when a removal exceeds the held quantity.
- Provide the current-state queries Rune conditions will need, such as quantity of a resource at least N, and whether a healing Item is available.
- Keep Rune Items and charge-bearing Items representable without special-casing them.
- Publish inventory mutations through the authoritative simulation transaction so Known State refreshes once with current quantities.

## Out of scope
- Equipment slots and prerequisites (T-023).
- Rune ownership and charge semantics (T-066).
- Crafting (deferred; see PA-CRAFT-002).

## Acceptance criteria
- [ ] Stackable resources aggregate rather than creating duplicate entries.
- [ ] Quantity queries return current state with no historical totals.
- [ ] Removing more than is held fails explicitly rather than going negative.
- [ ] A new Item category can be added through data alone.
- [ ] One inventory transaction produces one current-state refresh, with no intermediate quantity exposed.

## Verification
- Tests: stacking, quantity query, over-removal failure, data-only addition, and one-boundary inventory refresh.

## Invariants to preserve
- Rune conditions read current inventory facts, never historical ones.
