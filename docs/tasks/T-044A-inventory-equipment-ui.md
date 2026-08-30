# T-044A — Inventory and equipment UI

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-041, T-022, T-023, T-032
- **Requirements:** PA-UI-001, PA-UI-002, PA-ITEM-001, PA-ITEM-002, PA-CORE-002

## Goal
Give the player a supported in-client path to inspect what they carry and to equip and unequip Items, so
manual gameplay never depends on a debug command.

## Scope
- Provide an inventory screen listing carried Items with stack counts and Item details.
- Provide equip and unequip through the shared action layer, including the Pickaxe.
- Show currently equipped Items and any unmet equipment prerequisite with its reason.
- Reflect inventory and equipment changes made by manual play and by automation identically.
- Drive the list from the content registry so a new Item category needs no UI change.

## Out of scope
- Character statistics and Skill progress (T-044B).
- Rune ownership and charges (T-066A).
- Seal resource staging (T-114A).

## Acceptance criteria
- [ ] Carried Items, stack counts, and details are inspectable in the shipped client.
- [ ] The Pickaxe can be equipped and unequipped from this screen, and its equipped state is visible.
- [ ] Equip and unequip route through the shared action pipeline, not a UI-only mutation.
- [ ] An unmet equipment prerequisite is shown with its reason rather than silently failing.
- [ ] Adding a new Item definition requires no UI code change.

## Verification
- Client run: open the inventory, equip the Pickaxe, mine, unequip it, and confirm the mining attempt then
  reports No Pickaxe. Tests for the model-level equip/unequip routing and prerequisite reporting.

## Invariants to preserve
- Manual play is viable with no Weave configured and without entering a debug interface.
- UI categories and counts are driven by the registry, not fixed lists.
