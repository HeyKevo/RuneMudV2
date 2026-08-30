# T-019A — Spatial line-of-sight query foundation

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-019, T-010, T-018
- **Architecture contracts:** RM-ARC-002, RM-ARC-003
- **Requirements:** PA-KNOW-002, PA-COMBAT-021, PA-TILE-008

## Goal
Provide the reusable position-to-position line-of-sight query perception needs, before perception exists,
so T-020 does not have to depend on the later combat integration task.

## Scope
- Implement a line-of-sight query between two positions against the Tile's static collision geometry.
- Account for Entity footprints where the policy says they obstruct, using the shared footprint model.
- Express the rule behind one replaceable policy seam so the deferred final line-of-sight design can
  replace it without touching callers.
- Keep the query pure and side-effect free so both perception and later combat previews may call it.
- Provide the obstruction-change notification perception needs to know when to refresh (RM-ARC-003).

## Out of scope
- Combat action line-of-sight requirements, target previews, and combat visibility refresh (T-055).
- Cover, concealment degrees, and partial obstruction rules, which are deferred.
- Perception state itself (T-020).

## Acceptance criteria
- [ ] A solid object between two positions blocks the query; an unobstructed pair passes.
- [ ] The query is side-effect free and callable from perception without combat being present.
- [ ] The rule sits behind one seam that can be replaced without changing call sites.
- [ ] A change in obstructing geometry or occupancy raises the notification perception refreshes on.
- [ ] Irregular Tile geometry is handled without special-casing.

## Verification
- Tests: obstruction and clear cases, purity, irregular geometry, obstruction-change notification, and
  replacement of the policy behind the seam without touching callers.

## Invariants to preserve
- Line-of-sight rules remain an extensible boundary, not a frozen formula.
- Tile identity and geometry are independent of pixel dimensions.
