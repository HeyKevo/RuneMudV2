# T-117 — Item, resource, and container content

- **Phase:** 11 — Representative content
- **Depends on:** T-115, T-022, T-023, T-024, T-025
- **Requirements:** PA-ITEM-003, PA-ITEM-004, PA-GATHER-001, PA-SEAL-005, PA-CRAFT-001, PA-CRAFT-002

## Goal
Author the minimum item, resource, and container content the scenarios require.

## Scope
- Author a Pickaxe or equivalent mining tool, required by the Gather action.
- Author Iron or an equivalent gathered resource, with its Node.
- Author Wood or another resource usable to influence Seal creation.
- Author one ordinary loot Item and one chest or container.
- Optionally author one simple Station and recipe to demonstrate future crafting, only if it does not delay the core loop.
- Keep every definition data-driven with provisional values.
- Ensure the Item model permits Items to be combined by recipes at a Station later, and permits Runes to be obtained through crafting or inscription later, without committing to those systems now.

## Out of scope
- A crafting economy, which is explicitly not required.
- Final item catalogue and balance.

## Acceptance criteria
- [ ] The Pickaxe gates mining and its absence yields No Pickaxe.
- [ ] Iron is gatherable and stacks in inventory.
- [ ] Wood can be staged to influence Seal creation.
- [ ] A chest yields a loot Item.
- [ ] Any crafting content added is minimal and does not block the core loop.
- [ ] The Item model can express a recipe, a Station, and a crafted Rune source without redesign.

## Verification
- Run the client: mine with and without the Pickaxe, gather Iron, stage Wood, and open the chest.

## Invariants to preserve
- Crafting must not delay the core manual and automation loop.
