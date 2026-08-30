# T-023 — Equipment and equipment prerequisites

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-022, T-020A
- **Architecture contracts:** RM-ARC-003, RM-ARC-004
- **Requirements:** PA-ITEM-003, PA-CORE-001

## Goal
Support equipped Items and let actions declare equipment prerequisites, so mining without a Pickaxe fails for the same reason manually and automatically.

## Scope
- Model equipment slots and the equipped state of an Item.
- Provide an "is equipped" query usable by both action validation and Rune conditions.
- Define how an action declares an equipment prerequisite, so validation is shared rather than duplicated per action.
- Ensure the failure reason is specific enough to display, for example No Pickaxe.
- Publish equip/unequip through the authoritative transaction so Known State and action availability refresh once.

## Out of scope
- The Gather action itself (T-030).
- Final equipment stats, durability, or slot catalogue.

## Acceptance criteria
- [ ] An Item can be equipped and unequipped, and the state is queryable.
- [ ] An action can declare an equipment prerequisite once and have it enforced for manual and automated requests alike.
- [ ] A missing prerequisite yields a specific, displayable reason.
- [ ] Equip/unequip creates one current-state refresh and changes prerequisite availability immediately afterward.

## Verification
- Tests: equip and unequip, one-boundary Known State refresh, prerequisite enforcement, and identical failure reason from manual and automated requests.

## Invariants to preserve
- Automation must not bypass a restriction that applies manually.
