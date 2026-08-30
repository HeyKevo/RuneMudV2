# T-020 — Perception, visibility, and concealment state

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-018, T-019A
- **Architecture contracts:** RM-ARC-002, RM-ARC-003
- **Requirements:** PA-KNOW-002, PA-KNOW-003, PA-COMBAT-004, PA-COMBAT-011

## Goal
Model whether world content is currently perceived by the Character, so concealed content can exist in the simulation without being known.

## Scope
- Give Entities, Nodes, Items, and containers a perception/visibility state relative to the Character: known, unknown, concealed, or a comparable open set.
- Implement the detection step that converts eligible world content into known content, using the rules available in pre-alpha (presence in the Tile, line of sight, and a concealment flag are sufficient).
- Use the replaceable line-of-sight query from T-019A. Do not depend on the later combat integration in T-055.
- Produce typed detection results such as Hostile Detected, Node Detected with Type, Item Detected, and
  Chest Detected as data, for T-020A to publish as part of a committed change set.
- Do not publish an automation decision point per detected object. One scan must not emit results one at a
  time into the decision scheduler; the commit and publication boundary is owned by T-020A (RM-ARC-002).
- Allow a concealed Entity to become known through a legitimate reveal event.

## Out of scope
- Refresh triggers, snapshot commit, versioning, and change-set publication (T-020A).
- The Known State query API itself (T-021).
- Final stealth, Shroud, Search, and visibility rules (deferred by specification section 21).

## Acceptance criteria
- [ ] A concealed hostile exists in the Tile and in the simulation while remaining unknown to the Character.
- [ ] Detection produces typed results carrying enough context for a target-dependent action.
- [ ] A reveal event transitions a concealed Entity to known and produces the corresponding detection result.
- [ ] A single scan produces its results as one collection; no per-object decision point is raised here.
- [ ] Line of sight is consumed through the T-019A query, with no dependency on combat.

## Verification
- Tests: concealed entity remains unknown, detection produces typed results as one collection, reveal
  transitions state, line-of-sight obstruction prevents detection through the T-019A query, and no decision
  point is raised from inside a scan.

## Invariants to preserve
- Perception converts eligible world information into Known State; automation evaluates only the result.
