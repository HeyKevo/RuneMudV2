# T-037 — Y-axis depth sorting

- **Phase:** 4 — Presentation baseline
- **Depends on:** T-036
- **Requirements:** PA-VIS-007

## Goal
Sort characters, entities, and props by depth so the Character correctly passes behind and in front of world objects.

## Scope
- Implement Y-axis depth sorting or an equivalent producing the same visible behavior.
- Apply it consistently to the Character, other Entities, Nodes, containers, and props.
- Define the sort anchor per object so tall objects sort by their base rather than their center.

## Out of scope
- Foreground occlusion fading (T-038).

## Acceptance criteria
- [ ] The Character renders behind an object when above it and in front when below it.
- [ ] Entities and props sort consistently against each other.
- [ ] Tall objects sort by their ground anchor.

## Verification
- Run the client and walk the Character around a tree, a wall, and another Entity, confirming correct ordering in both directions.

## Invariants to preserve
- Depth behavior must be identical in every environment type.
