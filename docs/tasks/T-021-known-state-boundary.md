# T-021 — Known State boundary and query API

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-020, T-017
- **Requirements:** PA-KNOW-001, PA-KNOW-002, PA-KNOW-004, PA-MAP-003

## Goal
Build the enforceable wall between full world state and what Rune automation may see. This is the highest-risk boundary in the project.

## Scope
- Define a Known State facade exposing only information the Character legitimately knows: current Tile identity and bounds, known exits, known Entities with known properties, known Nodes, known Items and containers, own health, resources, statuses, inventory, equipment, and Skills.
- Route every Rune selector, condition, trigger, and player-facing explanation through this facade.
- Prevent the Automation layer from referencing simulation internals at all, enforced by the T-004 dependency check.
- Provide a separate, structurally distinct development-only omniscient view for diagnostics, which automation cannot reach.
- Ensure the facade is current-state only and carries no historical memory.

## Out of scope
- Selector Runes built on top of this (T-069).
- Metrics and analytics (T-125).

## Acceptance criteria
- [ ] A concealed hostile exists but is not returned by any Known State query.
- [ ] A hidden Node exists but cannot be reached by gathering automation.
- [ ] After a legitimate reveal, the same entity becomes eligible for the appropriate queries.
- [ ] The development omniscient view is a separate API that Automation code cannot compile against.
- [ ] The facade exposes no prior-Tile contents, run counters, or other historical memory.

## Verification
- Tests: concealed hostile invisible to hostile selectors, hidden Node untargetable, post-reveal eligibility, omniscient-view isolation enforced by the dependency check, and absence of history in the facade surface.

## Invariants to preserve
- Do not satisfy this by hiding information only in the UI; the decision layer itself must be isolated.
- The Rune decision engine maintains no historical gameplay memory.
