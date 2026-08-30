# T-020A — Perception refresh and atomic Known State commit

- **Phase:** 2 — Entities, Items, Nodes, Skills
- **Depends on:** T-020, T-005A, T-019A
- **Architecture contracts:** RM-ARC-002, RM-ARC-003, RM-ARC-004
- **Requirements:** PA-KNOW-002, PA-KNOW-003, PA-KNOW-004, PA-EXEC-003

## Goal
Make perception a transaction. One scan produces one immutable, versioned Known State snapshot and one
decision boundary, so automation can never decide against a half-published scan.

## Scope
- Implement the single perception service that owns current knowledge of Entities, Nodes, Items,
  containers, exits, and registered environmental state.
- Implement the full refresh trigger list in RM-ARC-003. This includes world/perception inputs—Tile entry, Character movement, other Entity movement, content appearing/disappearing/respawning/depleting, concealment/reveal, LOS obstruction, lighting/perception modifiers, and combat position/visibility changes—and Character self-state inputs—health, action resources, inventory, equipment, Skills, statuses, ability availability/cooldowns, Rune ownership, and Rune charges.
- Build a complete `KnownStateSnapshot` per refresh, immutable for the duration of a decision cycle and
  carrying a monotonically increasing version token.
- Commit the snapshot atomically, then publish exactly one decision boundary carrying the change set.
- Coalesce every low-level event from one authoritative simulation transaction into that single boundary,
  with multiple recorded reasons where applicable.
- Keep typed detection events for trace and UI, published as part of the committed change set, never
  racing the decision scheduler ahead of the commit.
- Remove a target from Known State when it moves out of perception, is depleted, or becomes concealed.
- Trace decision-cycle ID, Known State version, and coalesced reasons per commit.

## Out of scope
- The Known State query facade surface (T-021).
- Rule evaluation and fallthrough behavior (T-081, T-081A).
- Persistent map discovery, which is a separate system (T-017).

## Acceptance criteria
- [ ] A Tile containing an Iron Node and a hostile commits both in one snapshot and publishes one boundary.
- [ ] Detection enumeration order cannot change which rule wins; only priority can.
- [ ] A snapshot is immutable for the decision cycle and its version increases monotonically.
- [ ] An object moving out of sight is removed from current Known State on the next commit.
- [ ] A concealed actor's reveal updates Known State exactly once.
- [ ] A Node respawning becomes known without leaving and re-entering the Tile.
- [ ] One representative mutation from each self-state family—health/resource, inventory/equipment, Skill/status, and ability/Rune availability—commits a fresh Known State version without a Tile transition.
- [ ] One gather action changing inventory, Node availability, Skill experience, and Known State produces
      exactly one decision boundary, not four.
- [ ] Traces carry decision-cycle ID, Known State version, and all coalesced reasons.

## Verification
- Tests: atomic dual-detection commit, order independence, snapshot immutability and version monotonicity,
  target removal on loss of perception, single-commit reveal, in-place respawn visibility, self-state-family refreshes, single boundary for a multi-effect action, and trace field presence.

## Invariants to preserve
- Perception converts eligible world information into Known State; automation evaluates only the result.
- Current object knowledge is current-state information, never automation memory.
- No optimization may leave a stale target in Known State.
