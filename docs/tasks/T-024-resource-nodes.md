# T-024 — Resource Nodes, availability, and respawn

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-013, T-022
- **Requirements:** PA-GATHER-001, PA-GATHER-004, PA-SEAL-010

## Goal
Support harvestable Nodes on a Tile with a Type, current availability, interaction range, output Items, and configurable replenishment.

## Scope
- Define the Node definition and Node instance over the content registry: Type, interaction range, output Item table, and optional respawn configuration.
- Model current availability as state: available, depleted, or a future comparable value.
- Implement depletion on successful harvest and configurable respawn back to available.
- Ensure detection and gathering read current availability rather than any historical memory.

## Out of scope
- The Gather action (T-030) and Skill progression (T-026).
- Final resource economy and respawn tuning.

## Acceptance criteria
- [ ] A Node exposes Type, current availability, interaction range, and outputs.
- [ ] A harvested Node becomes depleted and later returns to available under its configuration.
- [ ] A depleted Node is not returned by "available Node of Type" queries.
- [ ] A new Node Type can be added through data alone.

## Verification
- Tests: availability transitions, respawn, exclusion of depleted Nodes from availability queries, data-only Node Type addition.

## Invariants to preserve
- Detection and gathering use current state, never historical memory.
