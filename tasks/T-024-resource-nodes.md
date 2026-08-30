# T-024 — Resource Nodes, availability, and respawn

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-013, T-022, T-005A, T-020A
- **Architecture contracts:** RM-ARC-001, RM-ARC-003
- **Requirements:** PA-GATHER-001, PA-GATHER-004, PA-SEAL-010

## Goal
Support harvestable Nodes on a Tile with a Type, current availability, interaction range, output Items, and configurable replenishment.

## Scope
- Define the Node definition and Node instance over the content registry: Type, interaction range, output Item table, and optional respawn configuration.
- Model current availability as state: available, depleted, or a future comparable value.
- Implement depletion on successful harvest and configurable respawn back to available.
- Schedule respawn through the authoritative simulation clock in T-005A. Do not create an independent engine
  timer, and persist a due time or remaining duration rather than a timer handle (RM-ARC-001).
- Emit a world-state change on depletion and on respawn so the perception service refreshes and the Node's
  new availability enters Known State without leaving and re-entering the Tile (RM-ARC-003).
- Defer any availability or spawn change that would add an encounter participant or otherwise violate combat
  isolation while the Tile is in combat; apply it when the encounter ends.
- Ensure detection and gathering read current availability rather than any historical memory.

## Out of scope
- The Gather action (T-030) and Skill progression (T-026).
- Seal population and replenishment (T-113).
- Final resource economy and respawn tuning, which remain provisional data.

## Acceptance criteria
- [ ] A Node exposes Type, current availability, interaction range, and outputs.
- [ ] A harvested Node becomes depleted and later returns to available under its configuration.
- [ ] A depleted Node is not returned by "available Node of Type" queries.
- [ ] Respawn is scheduled on the simulation clock and advances deterministically in a headless test.
- [ ] A respawn becomes known without the Character leaving and re-entering the Tile.
- [ ] A respawn due while the Tile is in combat is deferred and applies after the encounter ends.
- [ ] Respawn state persists as a due time or remaining duration, never an engine timer handle.
- [ ] A new Node Type can be added through data alone.

## Verification
- Tests: availability transitions, deterministic clock-driven respawn, in-place perception refresh on
  respawn, deferral of a respawn due during combat, durable timer representation, exclusion of depleted
  Nodes from availability queries, and data-only Node Type addition.

## Invariants to preserve
- Detection and gathering use current state, never historical memory.
- Combat must not gain unexpected reinforcements from a timer.
