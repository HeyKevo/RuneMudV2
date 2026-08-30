# T-020 — Perception, visibility, and concealment state

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-018
- **Requirements:** PA-KNOW-002, PA-KNOW-003, PA-COMBAT-004, PA-COMBAT-011

## Goal
Model whether world content is currently perceived by the Character, so concealed content can exist in the simulation without being known.

## Scope
- Give Entities, Nodes, Items, and containers a perception/visibility state relative to the Character: known, unknown, concealed, or a comparable open set.
- Implement the detection step that converts eligible world content into known content, using the rules available in pre-alpha (presence in the Tile, line of sight, and a concealment flag are sufficient).
- Emit typed detection results such as Hostile Detected, Node Detected with Type, Item Detected, and Chest Detected.
- Allow a concealed Entity to become known through a legitimate reveal event.

## Out of scope
- The Known State query API itself (T-021).
- Final stealth, Shroud, Search, and visibility rules (deferred by specification section 21).

## Acceptance criteria
- [ ] A concealed hostile exists in the Tile and in the simulation while remaining unknown to the Character.
- [ ] Detection produces typed results carrying enough context for a target-dependent action.
- [ ] A reveal event transitions a concealed Entity to known and emits the corresponding detection result.

## Verification
- Tests: concealed entity remains unknown, detection emits typed results, reveal transitions state, and line-of-sight obstruction prevents detection.

## Invariants to preserve
- Perception converts eligible world information into Known State; automation evaluates only the result.
