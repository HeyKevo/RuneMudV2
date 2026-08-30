# T-113 — Seal population and respawn

- **Phase:** 10 — Seals
- **Depends on:** T-112, T-024, T-025, T-019
- **Requirements:** PA-SEAL-010, PA-GATHER-004, PA-ITEM-004

## Goal
Populate generated Seal Tiles with enemies, Nodes, and loot, and demonstrate at least one repeatable source so a Rune route keeps finding changing current state.

## Scope
- Fill module content slots with enemies, harvestable Nodes, and at least one chest or loot source, using the seeded generation stream and the influence weighting.
- Configure respawn or replenishment on at least one enemy or resource source.
- Ensure detection and gathering read current availability, so a depleted Node is simply not selectable until it returns.
- Keep spawn tables data-driven.

## Out of scope
- Enemy AI behavior (T-116).
- Final population balance.

## Acceptance criteria
- [ ] A generated Seal contains enemies, at least one harvestable Node type, and at least one loot source.
- [ ] At least one source repeatably replenishes.
- [ ] Population is reproducible for a given generation identity.
- [ ] Spawn tables are data, not code.

## Verification
- Tests: population presence, respawn over simulated time, reproducibility at a fixed identity, and data-driven spawn tables.

## Invariants to preserve
- Exact reset rules are provisional and must remain easy to change.
