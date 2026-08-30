# Rune MUD Pre-Alpha Architecture Contracts

**Status:** Normative for the task package in this directory.
**Derived from:** `docs/Rune_MUD_Microtask_Remediation_Specification.md`, Section 4.
**Baseline:** `docs/Rune_MUD_Pre-Alpha_Specification.md` remains the authoritative product specification.

These contracts exist to make the existing `PA-*` product requirements implementable and mutually
consistent. They are **pre-alpha technical contracts**, not product decisions. Where a contract names
a default policy, that default is replaceable; where it names a structure, that structure is required.

None of these contracts settles a deferred game-design question. Where a deferred product decision is
adjacent, the contract fixes only the boundary, never the final rule.

## How tasks reference these

An affected task carries an optional field directly under its dependency line:

```markdown
- **Architecture contracts:** RM-ARC-002, RM-ARC-003
```

Every `RM-ARC-*` contract must be cited by at least one implementation task and verified by T-138.

---

## RM-ARC-001 — Authoritative simulation clock

All gameplay-domain time comes from one replaceable simulation clock abstraction.

The clock must support:

- a monotonic current simulation time;
- scheduled callbacks or due-time queries;
- cancellation;
- pause and resume;
- deterministic advancement in headless tests;
- conversion between engine time and domain time at exactly one adapter boundary.

Domain systems must not create independent engine timers for Node respawn, population replenishment,
statuses, delayed actions, or metrics windows.

Combat initiative and turns are encounter state, not wall-clock timers. If a world respawn becomes due
while its Tile is in combat, the spawn is deferred until the encounter ends. Pre-alpha combat must not
gain unexpected reinforcements from a timer.

Durable timers save a due time or remaining duration, never an engine timer handle.

**Owned by:** T-005A. **Consumed by:** T-024, T-113, T-120, T-125, T-125A.

---

## RM-ARC-002 — Atomic perception and Known State commit

Perception updates Known State as an atomic transaction.

Required sequence:

```text
Simulation mutation or Tile entry
-> refresh perception
-> build complete current Known State snapshot
-> commit snapshot with a new version
-> publish one decision boundary containing the change set
-> allow automation to evaluate
```

The runtime must never begin deciding after the first detected object while the rest of the same
perception scan is still being published.

A Tile containing an Iron Node and a hostile therefore exposes both known results to the same priority
evaluation. Behavior is determined by rule priority, not by event emission order.

`KnownStateSnapshot` is immutable for the duration of a decision cycle and carries a monotonically
increasing version or equivalent revision token.

Typed detection events may still exist for trace and UI purposes, but they are published as part of the
committed change set. They must not independently race the decision scheduler before the snapshot commit.

**Owned by:** T-020A. **Consumed by:** T-019A, T-020, T-021, T-080, T-081A, T-133.

---

## RM-ARC-003 — Perception refresh lifecycle

A single perception service owns current knowledge of Entities, Nodes, Items, containers, exits, and
relevant environmental state.

It refreshes when any input affecting current perception changes, including at minimum:

- entering a Tile;
- Character movement inside a Tile;
- another Entity moving;
- an Entity, Node, Item, or container appearing, disappearing, respawning, or being depleted;
- concealment, invisibility, stealth, or reveal state changing;
- line-of-sight obstruction changing;
- a combat action changing position or visibility;
- lighting or another registered perception modifier changing;
- combat starting or ending when that changes available information.

The service may optimize refreshes, but no optimization may leave a stale target in Known State.

Current Entity and object knowledge is current-state information, not automation memory. Persistent map
discovery is a separate system (T-017).

**Owned by:** T-020A. **Consumed by:** T-019A, T-020, T-021, T-024, T-055, T-113.

---

## RM-ARC-004 — Coalesced decision boundaries

Low-level events produced by one authoritative simulation transaction are coalesced into one automation
decision boundary.

One completed gather action may change inventory, Node availability, Skill experience, and Known State.
It must not cause four competing automation evaluations against partially updated state.

A decision boundary may carry multiple reasons, but it evaluates against exactly one committed Known
State version.

The trace records:

- decision-cycle ID;
- Known State version;
- all coalesced trigger reasons;
- rules evaluated;
- selected action or idle result.

**Owned by:** T-020A and T-081A. **Consumed by:** T-007, T-080, T-083, T-085, T-106, T-125A.

---

## RM-ARC-005 — Rule eligibility and soft-failure fallthrough

At each decision cycle, rules are evaluated deterministically in priority order against one Known State
snapshot.

A rule is eligible only when:

1. its trigger is active;
2. all conditions pass;
3. required target context exists;
4. the action or called Routine is structurally valid;
5. a side-effect-free availability check reports that it can currently be attempted.

An unavailable higher-priority rule is not selected. Evaluation continues to the next rule.

If an action is attempted and returns a soft result without producing an authoritative state change, that
rule is marked attempted for the remainder of the current decision cycle and evaluation continues below
it. The runtime must not immediately start a fresh cycle and select the same rule again.

```text
Iron Detected -> Mine -> Failed: No Pickaxe
```

The mining rule is skipped for the remainder of that decision cycle; lower-priority behavior may proceed.

```text
Health < 50% -> Heal -> Unavailable: Insufficient Mana
```

The Heal rule is skipped for the remainder of that decision cycle; a lower-priority combat action may
proceed.

A rule becomes eligible again when a new decision boundary is produced by an authoritative state change
or another legitimate trigger.

No rule executes twice in one decision cycle unless an explicit supported construct requires it. The
pre-alpha has no general loop Rune.

**Owned by:** T-081A. **Consumed by:** T-081, T-082, T-083, T-084, T-085, T-088, T-089, T-125A, T-131.

---

## RM-ARC-006 — Action execution lifecycle

Every gameplay action uses one shared lifecycle:

```text
Requested
-> Availability Checked
-> Validated
-> Committed
-> Resolving
-> Completed with ActionResult
```

The availability check is side-effect free and usable by both manual UI and automation rule selection.

Pre-alpha default semantics:

- Before Commit: cancellation or interruption consumes no AP, resource, Item, or limited-use Rune charge.
- At Commit: declared costs and charges are consumed or reserved exactly once.
- After Commit: an interruption returns `Interrupted`; costs are not refunded by default.
- Effects apply atomically at resolution unless an action explicitly declares staged effects.
- Staged/partial effects are not required for pre-alpha.
- An exception becomes an explicit `Failed` result with a reason and a trace entry.

Each action definition declares:

- availability requirements;
- cost policy;
- commit point;
- interruptibility;
- control claims;
- effect definitions;
- result and failure policy.

**Owned by:** T-027A. **Consumed by:** T-027 through T-034, T-046, T-057, T-057A, T-059, T-135.

---

## RM-ARC-007 — Active action control claims

Manual takeover conflicts are determined from the currently executing or pending automated action, not
from the kinds of Weaves configured in the Rune Set.

Each action declares one or more control claims from an extensible set such as:

- Movement;
- Interaction;
- Combat Action;
- Target Selection;
- Reaction;
- Inventory/Equipment.

A manual command conflicts when its required claims intersect an active or pending automated action's
claims.

If claims conflict:

1. accept the manual command;
2. stop the full Automation Runtime at the next safe action boundary;
3. cancel an uncommitted automated action immediately;
4. allow an already committed atomic action to resolve;
5. execute the queued manual command as soon as legal;
6. discard all transient automation execution state.

If claims do not conflict and the selected Rune Set intentionally leaves that capability manual, the
manual command executes while unrelated Reflex monitoring remains active.

During the Character's combat turn, manual takeover preserves remaining legal AP and Movement Allowance
after any already committed action resolves. During another combatant's turn, manual ordinary actions
remain illegal, but Stop Automation remains available.

**Owned by:** T-027A and T-092. **Consumed by:** T-033, T-062, T-089, T-106, T-127, T-129.

---

## RM-ARC-008 — Movement failure severity

Not every navigation failure is a Movement Stop.

Every movement request declares its intent/failure severity.

Hard Movement Stop applies only to movement required to advance the active movement objective:

- a required cardinal route step;
- return to the configured route start;
- an explicitly declared must-reach movement objective.

Soft movement failure applies by default to movement performed inside a task Routine, including
navigating to a Node, chest, Item, or selected interaction target.

```text
Route step North -> No North Exit -> Movement Stop
```

```text
Mine Target Routine -> Iron Node unreachable -> Failed: Target Unreachable -> continue
```

A caller may explicitly mark a movement objective as hard, but hardness is data/configuration, never
inferred from all movement actions.

**Owned by:** T-029 and T-087. **Consumed by:** T-015, T-086, T-130.

---

## RM-ARC-009 — Stable identity for authored objects

All player-authored and referenced objects carry immutable internal IDs separate from display names.

Required stable identities include at minimum:

- `WeaveId`;
- `RuneSetId`;
- `RuleId`;
- `RuneInstanceId`;
- content-definition IDs already established by the registry (T-006).

Routine calls, Switch Focus exits, Rune Set membership, and all saved references use stable IDs. Display
names may change and need not be globally unique.

Required behavior:

- renaming never breaks a reference;
- duplicating creates new IDs;
- saving and loading preserves IDs;
- missing IDs produce structured validation errors;
- deletion of a referenced Weave is blocked in pre-alpha until references are removed;
- the UI lists all referrers when deletion is blocked.

A Routine or Focus reference is never stored by player-facing name.

**Owned by:** T-072A. **Consumed by:** T-071, T-075, T-076, T-093A, T-101, T-120, T-122, T-134.

---

## RM-ARC-010 — Combat turn authority

The encounter owns one authoritative current actor.

Every ordinary combat action validates an encounter-issued turn-authority token, or equivalent proof,
establishing that:

- the encounter is active;
- the requesting Entity is the current actor;
- the action is legal in the current phase;
- required AP and Movement Allowance remain.

Reactions are the only pre-alpha exception. A Reaction validates a live reaction-opportunity token
carrying its trigger, eligible reactor, legal targets, and expiration rule.

Manual input, enemy AI, and Rune automation all submit actions through the same authority checks.

A non-current actor cannot perform an ordinary combat action even if a caller directly constructs an
action request.

**Owned by:** T-047A. **Consumed by:** T-049, T-050, T-051, T-052, T-057, T-059, T-060A, T-061, T-062,
T-089, T-090, T-132.

---

## RM-ARC-011 — Generic ability effect model

Abilities must not require ability-ID-specific resolution branches.

An Ability definition contains one or more data-defined effects. The pre-alpha effect registry supports
at minimum:

- damage;
- healing;
- resource change;
- status application/removal extension point;
- forced movement extension point;
- ordered composite effects.

Exact damage formulas, status catalogues, and forced-movement rules remain provisional. The architecture
nevertheless supports them without redesigning the Ability or action pipeline.

Basic Attack, Whirlwind, and Forked Lightning use the same generic damage effect. Heal uses the generic
healing effect. Multi-target behavior comes from target-set resolution plus the same effect application,
never from special-case loops tied to an ability name.

Adding a new data-defined damaging or healing Ability must not require a new switch branch in the combat
resolver.

**Owned by:** T-057A. **Consumed by:** T-058, T-058A, T-059, T-116.

---

## RM-ARC-012 — Non-player combat turn driver

A generic non-player combat controller exists before manual-combat completion is claimed.

It must:

- act only when its Entity owns the current turn;
- request the same legal-choice set used by manual control and Rune automation;
- choose behavior deterministically from data-driven priorities;
- move, act, or End Turn through the shared action layer;
- never branch on a specific enemy definition ID;
- terminate its turn reliably.

Phase 5 may use clearly labeled test-fixture enemy definitions (T-058A). T-116 later replaces or extends
only the content data, never the turn driver.

**Owned by:** T-060A. **Consumed by:** T-062, T-116, T-126, T-132.

---

## RM-ARC-013 — Reaction ownership policy

Rune Sets explicitly define who controls Reaction opportunities.

Pre-alpha must support at least:

- **Manual Reactions:** prompt the player; automation does not choose the Reaction.
- **Automatic Reactions:** evaluate eligible Reaction Reflexes in priority order; if none produces a
  legal Reaction, decline without stalling.

A manual Reaction selected under Manual Reactions is nonconflicting and does not stop unrelated
automation.

If Automatic Reactions owns the opportunity, the normal manual Reaction prompt is not shown. The player
may still stop automation, subject to the opportunity's legal lifetime.

The policy is visible in the Rune Set UI and preserved in save data.

**Owned by:** T-089A. **Consumed by:** T-059, T-061B, T-076, T-090, T-102, T-122, T-137A.

---

## RM-ARC-014 — Combat automation snapshot

Combat uses a stable automation configuration snapshot for the encounter.

1. If automation is active when combat begins, the snapshot is created from the selected Rune Set at
   encounter start.
2. If combat begins manually and automation is first started during combat, the snapshot is created at
   that moment.
3. Once created, the snapshot remains authoritative until combat ends.
4. Editing a Weave or selecting another Rune Set during combat saves or queues the future configuration
   but does not alter the current snapshot.
5. Stopping automation discards runtime execution state but does not mutate the encounter snapshot.
6. Restarting automation during the same encounter creates a fresh runtime against the same frozen
   encounter snapshot.
7. On combat conclusion, the snapshot is discarded and queued edits/selections become active.

The snapshot stores configuration only. It never stores an instruction pointer, active call stack, or
resumable runtime position.

**Owned by:** T-091. **Consumed by:** T-076, T-092, T-102, T-137B.

---

## RM-ARC-015 — Exit knowledge states

Visible exit knowledge is separate from discovered destination knowledge.

A Character may know that the current Tile has a North doorway while not yet knowing the destination Tile.

The model and Known State distinguish at minimum:

- no exit;
- visible/known exit;
- blocked or locked visible exit;
- destination unknown;
- destination known/discovered;
- connection traversed.

The map may show an exit stub leading to unknown space without revealing the destination Tile.

Automation may author or attempt `Move North` when the exit or destination is uncertain. The action
resolves against runtime state.

**Owned by:** T-011 and T-017. **Consumed by:** T-042, T-044, T-086, T-123, T-137.

---

## RM-ARC-016 — Exploration entity occupancy

Entity footprints and dynamic occupancy apply during exploration as well as combat.

Manual movement and automated intra-Tile navigation must not pass through NPCs, enemies, or other
blocking Entities unless an explicit capability permits it.

The navigation system may replan around moving Entities. A temporary dynamic blockage is not
automatically a hard Movement Stop unless the active movement request is marked hard and cannot make
progress under its failure policy.

**Owned by:** T-018 (footprint foundation), T-014, T-015. **Consumed by:** T-053, T-087, T-130.

---

## RM-ARC-017 — Special transition extensibility

The pre-alpha ordinary Tile graph uses at most one North, South, East, and West connection per Tile.

Stairs, portals, ladders, and future special transitions must not be permanently defined as purely visual
variants of a cardinal exit. An extension point for non-cardinal or interactive transitions is preserved
while only the pre-alpha transitions actually required are implemented.

Ordinary door, path, tunnel, and bridge variants may remain cardinal presentation types.

The Seal Entrance return portal is a special interaction/transition and must not force a false cardinal
direction merely to fit the ordinary exit model.

**Owned by:** T-011. **Consumed by:** T-016, T-042, T-112.

---

## RM-ARC-018 — Seal creation transaction

Seal creation is transactional.

Pre-alpha default:

- staging reserves selected inventory quantities without consuming them;
- cancelling releases the reservation and changes nothing;
- committing Seal creation atomically consumes the staged resources exactly once;
- the exact committed resource set becomes part of the generation identity/influence inputs;
- if generation or persistence fails, the transaction rolls back, resources are restored, and no active
  Seal is created;
- retrying neither double-consumes nor double-refunds resources.

The consumption policy stays replaceable, but `ConsumeOnSuccessfulCreation` is the pre-alpha policy unless
the product owner explicitly changes it.

**Owned by:** T-114 and T-114B. **Consumed by:** T-110, T-111, T-114A, T-136.

---

## RM-ARC-019 — Human turns never auto-expire by no-progress protection

No-progress protection may end or yield an automated or non-player turn. It must not force-end a manually
controlled human turn merely because the player is thinking or has not yet submitted an action.

A manual turn ends only through End Turn or another explicit game rule. No manual-turn timeout is part of
pre-alpha.

**Owned by:** T-051 and T-047A. **Consumed by:** T-061B, T-088, T-126, T-137A.

---

## RM-ARC-020 — Determinism assertions

Determinism requires:

```text
same generation version + same seed + same relevant inputs -> structurally identical result
```

It does not require every distinct input combination to produce a distinct Map.

Changing a relevant input must change the canonical generation identity. A test may require a changed
*result* only when using a controlled fixture constructed to guarantee that the changed input affects
selection.

Statistical influence tests use a seed set or a controlled deterministic fixture. No test may assume that
one changed weight must alter one fixed-seed result.

**Owned by:** T-110. **Consumed by:** T-109B, T-111, T-113, T-123, T-136.

---

## Contract-to-task index

| Contract | Owning task(s) | Verified by |
|---|---|---|
| RM-ARC-001 | T-005A | T-024, T-113, T-125, T-125A, T-138 |
| RM-ARC-002 | T-020A | T-020, T-021, T-128, T-133, T-138 |
| RM-ARC-003 | T-020A | T-020, T-024, T-055, T-138 |
| RM-ARC-004 | T-020A, T-081A | T-080, T-106, T-125A, T-138 |
| RM-ARC-005 | T-081A | T-081, T-083, T-084, T-131, T-138 |
| RM-ARC-006 | T-027A | T-027, T-046, T-135, T-138 |
| RM-ARC-007 | T-027A, T-092 | T-127, T-129, T-138 |
| RM-ARC-008 | T-029, T-087 | T-086, T-130, T-138 |
| RM-ARC-009 | T-072A | T-101, T-122, T-134, T-138 |
| RM-ARC-010 | T-047A | T-089, T-090, T-132, T-138 |
| RM-ARC-011 | T-057A | T-058, T-116, T-138 |
| RM-ARC-012 | T-060A | T-062, T-126, T-132, T-138 |
| RM-ARC-013 | T-089A | T-090, T-102, T-137A, T-138 |
| RM-ARC-014 | T-091 | T-092, T-137B, T-138 |
| RM-ARC-015 | T-011, T-017 | T-042, T-044, T-123, T-137, T-138 |
| RM-ARC-016 | T-014, T-015, T-018 | T-053, T-130, T-138 |
| RM-ARC-017 | T-011 | T-112, T-138 |
| RM-ARC-018 | T-114, T-114B | T-136, T-138 |
| RM-ARC-019 | T-047A, T-051 | T-088, T-126, T-137A, T-138 |
| RM-ARC-020 | T-110 | T-109B, T-111, T-136, T-138 |
