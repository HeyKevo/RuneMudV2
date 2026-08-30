# T-113 — Seal population and respawn

- **Phase:** 10 — Seals
- **Depends on:** T-112, T-024, T-025, T-019, T-005A, T-058A
- **Architecture contracts:** RM-ARC-001, RM-ARC-003, RM-ARC-020
- **Requirements:** PA-SEAL-010, PA-GATHER-004, PA-ITEM-004

## Goal
Populate generated Seal Tiles with enemies, Nodes, and loot, and demonstrate at least one repeatable source so a Rune route keeps finding changing current state.

## Scope
- Fill module content slots with enemies, harvestable Nodes, and at least one chest or loot source, using the seeded generation stream and the influence weighting.
- Configure respawn or replenishment on at least one enemy or resource source, scheduled through the
  authoritative simulation clock in T-005A rather than an independent engine timer (RM-ARC-001).
- Emit a world-state change on respawn so perception refreshes and the change enters Known State without the
  Character leaving and re-entering the Tile (RM-ARC-003).
- Never spawn a new combatant into an active encounter. Defer a due population change on a Tile in combat and
  apply it after the encounter ends, or under a future explicit rule.
- Instantiate enemies from the labeled fixture definitions in T-058A until Phase 11 supplies representative
  content; do not create production enemy content here.
- Ensure detection and gathering read current availability, so a depleted Node is simply not selectable until it returns.
- Keep spawn tables data-driven.

## Out of scope
- The non-player turn driver (T-060A) and representative enemy content (T-116).
- Final population balance, which remains provisional data.

## Acceptance criteria
- [ ] A generated Seal contains enemies, at least one harvestable Node type, and at least one loot source.
- [ ] At least one source repeatably replenishes, driven by the simulation clock and deterministic in a
      headless test.
- [ ] A respawn becomes known without leaving and re-entering the Tile.
- [ ] A population change due while the Tile is in combat is deferred and applies after the encounter ends.
- [ ] No new combatant is ever added to an active encounter.
- [ ] Population is reproducible for a given generation identity.
- [ ] Spawn tables are data, not code.

## Verification
- Tests: population presence, clock-driven respawn over deterministic simulated time, in-place perception
  refresh on respawn, deferral of a population change due during combat, absence of mid-encounter
  reinforcement, reproducibility at a fixed identity, and data-driven spawn tables.

## Invariants to preserve
- Exact reset rules are provisional and must remain easy to change.
- Combat must not gain unexpected reinforcements from a timer.
