# T-032 — Item use and equip actions

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-022, T-023
- **Requirements:** PA-CTRL-002, PA-ITEM-002, PA-CORE-001

## Goal
Implement using a consumable Item and equipping or unequipping an Item as shared actions.

## Scope
- Implement Use Item: validate possession and any usage prerequisite, apply the effect, consume the Item on success only.
- Implement Equip and Unequip actions with slot validation.
- Return distinct reasons for not held, not usable here, and slot conflict.
- Ensure a failed use consumes nothing.

## Out of scope
- Status effect content and healing balance.
- Rune representation of item use.

## Acceptance criteria
- [ ] A successful use applies the effect and consumes exactly one Item.
- [ ] A failed use consumes nothing and returns a specific reason.
- [ ] Equip and unequip update equipped state and are visible to action prerequisites.
- [ ] Manual and automated requests behave identically.

## Verification
- Tests: successful use and consumption, failed use with no consumption, equip/unequip state, manual/automation parity.

## Invariants to preserve
- Costs and consumption are committed only on a genuine execution.
