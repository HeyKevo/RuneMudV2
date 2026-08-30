# Rune MUD Pre-Alpha Architecture Contracts

**Status:** Normative for the task package in this directory.  
**Baseline:** `docs/Rune_MUD_Pre-Alpha_Specification.md` remains the authoritative product specification.  
**Purpose:** Resolve technical interaction semantics required to implement the existing `PA-*` requirements consistently.

These are pre-alpha technical contracts, not final balance or content decisions. A task that cites one of these contracts must implement and verify it exactly. Where a policy is intentionally provisional, the implementation must preserve a replaceable seam.

## How tasks reference these

An affected task carries an optional field beneath its dependency line:

```markdown
- **Architecture contracts:** RM-ARC-002, RM-ARC-005
```

Every contract must be cited by at least one implementation task and verified by T-138.

---

## RM-ARC-001 — Authoritative simulation clock

All gameplay-domain time comes from one replaceable simulation clock abstraction.

The clock must support:

- monotonic simulation time;
- scheduled callbacks or due-time queries;
- cancellation;
- pause and resume;
- deterministic advancement in headless tests;
- conversion between engine time and domain time at exactly one adapter boundary.

Domain systems must not create independent engine timers for Node respawn, population replenishment, statuses, delayed actions, or metrics windows.

Combat initiative and turns are encounter state, not wall-clock timers. If a world respawn becomes due while its Tile is in combat, the spawn is deferred until the encounter ends. Durable timers save a due time or remaining duration, never an engine timer handle.

**Owned by:** T-005A. **Consumed by:** T-024, T-113, T-120, T-125, T-125A.

---

## RM-ARC-002 — Atomic perception and Known State commit

Perception updates Known State as one atomic transaction:

```text
Simulation mutation or Tile entry
-> refresh perception and Character self-state
-> build a complete current Known State snapshot
-> commit the immutable snapshot with a new version
-> publish one decision boundary containing the complete change set
-> allow automation to evaluate
```

The runtime must never decide after the first detected object while the remainder of the same scan is still being published. A Tile containing Iron and a hostile exposes both results to one priority evaluation. Typed detection events may exist for trace and UI, but cannot race the scheduler ahead of snapshot commit.

**Owned by:** T-020A. **Consumed by:** T-019A, T-020, T-021, T-080, T-081A, T-133.

---

## RM-ARC-003 — Known State refresh lifecycle

A single Known State/perception service owns the current information available to the Character and Rune runtime.

It refreshes when any input affecting current knowledge changes, including at minimum:

- entering a Tile;
- Character movement inside a Tile;
- another Entity moving;
- an Entity, Node, Item, or container appearing, disappearing, respawning, depleting, or changing availability;
- concealment, invisibility, stealth, reveal, line-of-sight obstruction, lighting, or another registered perception modifier changing;
- a combat action changing position or visibility;
- combat starting or ending where that changes available information;
- Character health or action resources changing;
- inventory, equipment, or container contents changing;
- Character Skills, statuses, ability availability/cooldowns, Rune ownership, or Rune charges changing.

The service may optimize refreshes but may not leave stale targets or stale Character state in Known State. Current knowledge is not historical automation memory. Persistent map discovery is a separate system.

**Owned by:** T-020A. **Consumed by:** T-019A, T-020, T-021, T-024, T-026, T-055, T-066, T-080, T-113.

---

## RM-ARC-004 — Coalesced decision boundaries

Low-level events produced by one authoritative simulation transaction are coalesced into one automation decision boundary against one committed Known State version.

One gather action may change inventory, Node availability, Skill experience, and Known State. It must not trigger four competing evaluations against partial state.

A decision boundary records:

- decision-cycle ID;
- Known State version;
- all coalesced trigger reasons;
- rules evaluated;
- selected action, continuation, or idle result.

Routine or Reflex completion without an authoritative state change does **not** create a new decision boundary merely because execution returned. It continues the current cycle and preserves same-cycle suppression. If the completed work changed authoritative state, the resulting commit creates the next boundary.

**Owned by:** T-020A and T-081A. **Consumed by:** T-007, T-080, T-083, T-084, T-085, T-106, T-125A.

---

## RM-ARC-005 — Rule eligibility, action attempts, and soft-failure fallthrough

At each decision cycle, rules evaluate deterministically in priority order against one Known State snapshot.

A rule is eligible for selection when:

1. its trigger is active;
2. all conditions pass;
3. required dynamic target context exists;
4. the Rune, action, or called Routine is structurally valid, owned/unlocked, and legal in the current broad context;
5. the rule has not already been attempted or suppressed in the current cycle.

A missing target makes a target-requiring rule ineligible. For example, `Attack Nearest Hostile` is not selectable when no known hostile target exists.

Mutable execution prerequisites do **not** silently remove an otherwise eligible rule. Missing tools, insufficient Mana, zero charges, cooldowns, unreachable task targets, and absent route exits are resolved through the shared action pipeline so they produce an observable typed result and reason. This is required for messages such as `No Pickaxe`, `Insufficient Mana`, and `No North Exit`.

A side-effect-free action preflight may predict that result for UI, but automation must not use the prediction to hide the attempt when the result is part of gameplay behavior.

If an attempted action returns a soft result without an authoritative state change, mark that rule attempted for the remainder of the current decision cycle and continue below it. A hard movement result follows RM-ARC-008 instead. A rule becomes eligible again only on a legitimate new decision boundary.

No rule executes twice in one decision cycle unless an explicit supported construct requires it. The pre-alpha has no general loop Rune.

**Owned by:** T-081A. **Consumed by:** T-027A, T-028, T-030, T-057, T-066, T-081, T-082, T-083, T-084, T-085, T-087, T-089, T-125A, T-131.

---

## RM-ARC-006 — Action execution lifecycle and outcome semantics

Every gameplay action uses one shared lifecycle:

```text
Requested
-> Addressability Checked
-> Preflight Validated
-> Committed
-> Resolving
-> Completed with ActionResult
```

Required semantics:

- Addressability is side-effect free and checks whether a request has a legal context and required target shape/context.
- Preflight is side-effect free and returns either `Ready` or the typed result/reason the request would produce immediately, such as `Failed: No Pickaxe` or `Unavailable: Insufficient Mana`.
- A submitted, addressable request emits that preflight result rather than being silently omitted.
- Before Commit, explicit cancellation returns `Cancelled`; external displacement may return `Interrupted`; neither consumes AP, resources, Items, or limited-use Rune charges.
- At Commit, declared costs and charges are consumed or reserved exactly once.
- After Commit, an atomic pre-alpha action is allowed to finish and returns its real `Success` or `Failed` outcome. A later control transfer interrupts the owning Weave activity, not the already completed action result.
- Post-Commit action interruption is permitted only for a future action explicitly declaring staged/partial effects and a defined partial-result policy. No pre-alpha action requires staged effects.
- Unexpected implementation exceptions become explicit `Failed` results with a reason and trace entry.

Each action definition declares availability/preflight requirements, costs, commit point, interruptibility, effects, and result/failure policy. Control claims are added and enforced by RM-ARC-007.

**Owned by:** T-027A. **Consumed by:** T-027 through T-034, T-046, T-057, T-057A, T-059, T-066, T-085, T-092, T-135.

---

## RM-ARC-007 — Active action control claims and stop boundary

Manual takeover conflicts are determined from the currently executing or pending automated action, not from configured Weave categories.

Each action declares one or more extensible control claims, including at minimum:

- Movement;
- Interaction;
- Combat Action;
- Target Selection;
- Reaction;
- Inventory/Equipment.

A legal manual command conflicts when its required claims intersect an active or pending automated action's claims.

On conflict:

1. accept the takeover request;
2. prevent the runtime from selecting any new automatic action immediately;
3. cancel an uncommitted automated action with `Interrupted: Player Override` and no consumed costs;
4. allow an already committed atomic action to finish with its real result;
5. stop the runtime at that action boundary and discard all transient automation activation state;
6. execute the manual command when it is legally available.

If claims do not conflict and the selected Rune Set intentionally leaves that capability manual, the command executes while unrelated automation remains active.

A manual ordinary combat command issued while another Entity owns the turn is accepted as a pending manual command intent under RM-ARC-025. The action request itself is not submitted until the Character has authority. Direct callers that bypass the command layer and submit an out-of-turn action request are rejected by RM-ARC-010. `Stop Automation` remains available at all times.

The UI changes immediately to `Stopping` when a stop is requested, then to `Off` after the current committed atomic action, if any, finishes. “Immediate Stop” means no new automatic action begins after the request; it does not roll back committed effects.

**Owned by:** T-027B and T-092. **Consumed by:** T-033, T-047B, T-062, T-079, T-089, T-103, T-106, T-127, T-129, T-125A.

---

## RM-ARC-008 — Movement failure severity

Not every navigation failure is a Movement Stop. Every movement request declares intent/failure severity.

Hard Movement Stop applies only to movement required to advance the active movement objective:

- a required cardinal route step;
- return to the configured route start;
- an explicitly declared must-reach movement objective.

Task navigation to a Node, chest, Item, or interaction target is soft by default.

```text
Route step North -> Failed: No North Exit -> Movement Stop
Mine Target Routine -> Failed: Target Unreachable -> continue
```

Hardness is data/configuration, never inferred from all movement actions.

**Owned by:** T-029 and T-087. **Consumed by:** T-015, T-086, T-130.

---

## RM-ARC-009 — Stable identity and authored-object lifecycle

All player-authored and referenced objects carry immutable internal IDs separate from display names.

Required stable identities include at minimum:

- `WeaveId`;
- `RuneSetId`;
- `RuleId`;
- `RuneInstanceId`;
- registry content-definition IDs.

Routine calls, Switch Focus exits, Rune Set membership, and saved references use stable IDs. Display names may change and need not be unique. Duplicating creates new IDs. Saving/loading preserves IDs. Missing IDs produce structured validation errors.

Pre-alpha deletion rules:

- deletion of a referenced Weave is blocked until references are removed, with all referrers listed;
- deletion of a Rune Set is blocked while it is selected, running, the source of an active combat snapshot, or queued for post-combat selection;
- the UI states every blocking reason and provides no path that leaves a dangling selected or queued ID.

Identity primitives must exist before any task stores a cross-Weave reference.

**Owned by:** T-063A and T-072A. **Consumed by:** T-071, T-072, T-075, T-076, T-093A, T-101, T-102, T-120, T-122, T-134.

---

## RM-ARC-010 — Combat turn authority

The encounter owns one authoritative current actor. Every ordinary combat action validates encounter-issued authority proving that the encounter is active, the requester is the current actor, the action is legal in the phase, and required AP/Movement Allowance remain.

Reactions are the sole pre-alpha exception and require a live reaction-opportunity token carrying trigger, reactor, legal targets, and expiration.

Manual input, non-player AI, and Rune automation submit through the same checks. A non-current actor cannot act even if a caller directly constructs a request.

**Owned by:** T-047A. **Consumed by:** T-049, T-050, T-051, T-052, T-057, T-059, T-060A, T-061, T-062, T-089, T-090, T-132.

---

## RM-ARC-011 — Generic Ability effect model

Abilities must not require Ability-ID-specific resolution branches.

The effect registry supports at minimum:

- damage;
- healing;
- resource change;
- status application/removal extension point;
- forced-movement extension point;
- ordered composite effects.

Exact formulas remain provisional. Basic Attack, Whirlwind, and Forked Lightning use the same generic damage effect. Heal uses the generic healing effect. Multi-target behavior comes from target-set resolution.

**Owned by:** T-057A. **Consumed by:** T-058, T-058A, T-059, T-116.

---

## RM-ARC-012 — Non-player combat turn driver

A generic non-player combat controller exists before manual-combat completion is claimed. It must:

- act only while its Entity owns the turn;
- use the same legal-choice source as manual control and Rune automation;
- choose deterministically from data-defined priorities;
- move, act, or End Turn through the shared action layer;
- avoid branches keyed to a specific enemy definition ID;
- reliably terminate its turn.

Phase 5 may use labeled fixture enemies. T-116 supplies shipping content data only.

**Owned by:** T-060A. **Consumed by:** T-062, T-116, T-126, T-132.

---

## RM-ARC-013 — Reaction ownership and default routing

Every Reaction opportunity is routed to exactly one owner.

Supported pre-alpha modes:

- **Manual Reactions:** show the player prompt; automation does not choose.
- **Automatic Reactions:** evaluate eligible Reaction Reflexes in priority order; if none produces a legal Reaction, decline cleanly.

Effective mode resolution:

1. Automation Off -> Manual.
2. No valid selected Rune Set or no combat snapshot -> Manual.
3. Active combat snapshot -> use the snapshot's mode.
4. Otherwise an active Rune Set -> use its configured mode.

The resolved owner is captured when the opportunity is created so both paths cannot fire. A manual Reaction under Manual mode is nonconflicting and does not stop unrelated automation. Under Automatic mode, no manual prompt appears. If automation is stopped before an Automatic Reaction commits and the token remains live, route the still-live opportunity once to Manual; otherwise decline it.

The mode is visible in Rune Set UI and persists as Rune Set configuration. The pending opportunity itself does not persist.

**Owned by:** T-059A and T-089A. **Consumed by:** T-059, T-061B, T-062, T-076, T-090, T-102, T-122, T-137A.

---

## RM-ARC-014 — Combat automation snapshot

Combat uses a stable automation configuration snapshot:

1. If automation is active when combat begins, create the snapshot from the selected Rune Set at encounter start.
2. If combat begins manually and automation first starts during combat, create it at that moment.
3. Once created, it remains authoritative until combat ends.
4. Edits and Rune Set selections made during combat save/queue future configuration but do not alter the snapshot.
5. Stopping automation discards runtime activation state but does not mutate the snapshot.
6. Restarting automation during the same encounter creates a fresh runtime against the same snapshot.
7. On combat conclusion, discard the snapshot and activate queued changes.

Queued selections and the snapshot are transient encounter state and are not persisted because pre-alpha does not save during combat.

**Owned by:** T-091. **Consumed by:** T-076, T-089A, T-092, T-102, T-137B.

---

## RM-ARC-015 — Exit knowledge states

Visible exit knowledge is separate from destination knowledge. The model distinguishes at minimum:

- no exit;
- visible/known exit;
- blocked or locked visible exit;
- destination unknown;
- destination known/discovered;
- connection traversed.

The map may show an exit stub into unknown space without revealing the destination. Automation may author or attempt a cardinal movement when destination information is uncertain; runtime resolves it.

**Owned by:** T-011 and T-017. **Consumed by:** T-042, T-044, T-086, T-123, T-137.

---

## RM-ARC-016 — Exploration Entity occupancy

Entity footprints and dynamic occupancy apply in exploration and combat. Manual movement and automated navigation cannot pass through blocking Entities unless an explicit capability permits it.

Navigation may replan around moving Entities. Temporary blockage is not automatically a hard Movement Stop unless the request is hard and its failure policy is met.

**Owned by:** T-010, T-014, T-015, T-018. **Consumed by:** T-053, T-087, T-130.

---

## RM-ARC-017 — Special transition extensibility

Ordinary Tile graph connections use at most one North, South, East, and West connection per Tile. Stairs, portals, ladders, and future special transitions retain a separate extension point and are not permanently reduced to decorative cardinal exits.

Door, path, tunnel, and bridge variants may be cardinal presentation types. The Seal return portal is a special interaction/transition and must not require a false cardinal direction.

**Owned by:** T-011. **Consumed by:** T-016, T-042, T-052, T-112.

---

## RM-ARC-018 — Seal creation transaction

Seal creation is transactional:

- staging reserves selected inventory quantities without consuming them;
- cancelling releases the reservation;
- committing atomically consumes staged resources exactly once;
- committed resources become generation identity/influence inputs;
- generation or persistence failure restores resources and creates no active Seal;
- retry cannot double-consume or double-refund.

`ConsumeOnSuccessfulCreation` is the replaceable pre-alpha policy.

**Owned by:** T-114 and T-114B. **Consumed by:** T-110, T-111, T-114A, T-136.

---

## RM-ARC-019 — Human turns never auto-expire through no-progress protection

No-progress protection may end or yield an automated or non-player turn. It must never force-end a manually controlled human turn merely because the player is thinking. A manual turn ends only through End Turn or another explicit game rule. No manual-turn timeout exists in pre-alpha.

**Owned by:** T-047A and T-051. **Consumed by:** T-061B, T-088, T-126, T-137A.

---

## RM-ARC-020 — Determinism assertions

Determinism requires:

```text
same generation version + same seed + same relevant inputs -> structurally identical result
```

It does not require every distinct input combination to produce a distinct Map. Changing a relevant input changes canonical generation identity. A changed result is required only under a controlled fixture guaranteed to make that input affect selection. Statistical influence tests use a seed set or controlled fixture.

**Owned by:** T-110. **Consumed by:** T-109B, T-111, T-113, T-123, T-136.

---

## RM-ARC-021 — Weave activation, Routine return, and interruption

Saved Weave definitions contain no execution position. A running Automation Runtime may hold transient activation state required to execute an uninterrupted graph.

Required semantics:

- A Focus, Reflex, or Routine activation starts at its entry point.
- An uninterrupted multi-step Routine may retain a transient node cursor while it is active.
- `Call Routine` creates a transient acyclic call frame containing the caller, call Rune, and result-routing outputs.
- A normal Routine `Return` delivers its result to that call Rune and follows the matching result branch exactly once. This is the mechanism required by branchable Routine results.
- At each authoritative state-change boundary, eligible Reflexes evaluate before an active Routine continues from its next node.
- A higher-priority Reflex interruption discards the displaced Routine/caller continuation frames. When the interrupting Reflex returns, the current Focus is freshly reevaluated from its entry using current Known State and permitted logical objective state; it does not resume the discarded call site.
- Automation Stop discards all activation cursors and call frames.
- Route cursor/objective state may exist only as transient Focus logical state during the current runtime. It is discarded on Stop; route restart follows PA-EXEC-025.
- No activation cursor or call frame may be saved.

Normal synchronous Routine return is not the forbidden instruction-pointer resume described by PA-EXEC-019; resuming a previously **interrupted or stopped** activation is forbidden.

**Owned by:** T-072, T-083, T-084, T-085. **Consumed by:** T-071, T-075, T-086, T-089, T-128, T-129.

---

## RM-ARC-022 — Live configuration application

Saved Weaves and Rune Sets may be edited while play continues, but behavior changes apply only at a coherent boundary.

- If automation is Off, save immediately; no runtime action occurs.
- Outside combat, a behavior-affecting edit to the selected Rune Set or any Weave it references requests an automatic runtime restart at the next safe action boundary. No new automatic action starts, an uncommitted action is cancelled, a committed atomic action finishes, transient activation state is discarded, and a fresh runtime starts from current Known State using the updated configuration.
- Editing an unselected/unreferenced object has no runtime effect.
- Display-name-only changes do not require a restart because references use stable IDs.
- During combat, RM-ARC-014 applies: save/queue the future configuration and keep the encounter snapshot unchanged until combat ends.

The UI must distinguish `Saved`, `Pending Restart`, and `Queued Until Combat Ends` where applicable.

**Owned by:** T-091A. **Consumed by:** T-076, T-079, T-101, T-102, T-103, T-137B.

---

## RM-ARC-023 — Pre-alpha save boundary

The pre-alpha supports saving only while no combat encounter is active.

- Save is disabled for the entire duration of combat, including between turns and at Reaction windows.
- No encounter, initiative, AP, Movement Allowance, Reaction opportunity, pending manual combat-command intent, combat snapshot, queued post-combat selection, or active Automation Runtime state is serialized.
- Loading restores a coherent exploration state with automation Off and the selected Rune Set preserved.
- If the application closes during combat, the next load uses the most recent valid pre-combat/out-of-combat save.

This is a valid implementation of PA-SAVE-004, which requires only saving outside combat or at safe combat boundaries. Mid-combat save/resume remains deferred.

**Owned by:** T-124. **Consumed by:** T-120, T-122, T-124A, T-137, T-138.

---

## RM-ARC-024 — Tile graph and scene-space independence

A generated Map is a graph of discrete MUD-room-style Tiles. Each Tile owns its own local geometry and scene space. Generation does not require every variable-size Tile to coexist in one globally packed, non-overlapping world plane.

Required rules:

- topology connects Tile identities through compatible directional sockets;
- each connection has reciprocal entry/exit semantics and local spawn anchors;
- crossing an exit transitions between Tile scene contexts;
- Tile pixel dimensions and local shapes do not determine graph identity or require global overlap resolution;
- map UI layout is an abstract presentation of the graph, not authoritative world geometry;
- a future seamless presentation may add placement metadata without changing the Map/Tile contract.

**Owned by:** T-109 and T-109A. **Consumed by:** T-016, T-044, T-108, T-109B, T-112, T-136.

---

## RM-ARC-025 — Manual command acceptance and deferred combat intent

The input layer accepts a player's ordinary combat command even when another Entity currently owns the turn, without bypassing turn authority.

Required behavior:

- The input layer stores at most one pending manual combat command intent for the Character. It does not submit an `ActionRequest` until the Character owns the turn.
- The intent stores the chosen action, parameters, and player-known target context. It reserves no AP, Movement Allowance, resource, Item, or Rune charge.
- A newly issued pending command replaces the previous one with visible feedback. The player may cancel it at any time.
- Combat conclusion, target invalidation that cannot be repaired, or leaving the encounter clears it with a specific reason. It is transient and never persisted.
- At the start of the Character's turn, before automation selects an ordinary action, revalidate the pending command against current Known State, turn authority, resources, range, LOS, and target legality.
- If legal, the pending manual intent has priority over automatic ordinary-action selection. If automation is active and the command conflicts with an automated control claim, apply RM-ARC-007, stop automation at the safe boundary, and execute the manual command.
- If no longer legal, clear it with the shared typed reason, consume nothing, and leave the Character's turn open. Automation may continue only if no takeover was required.
- Direct manual, AI, or automation `ActionRequest` objects submitted out of turn remain rejected by RM-ARC-010. The queue is an input-intent service, not an authority bypass.
- Reaction opportunities never enter this queue; RM-ARC-013 owns Reaction routing.

**Owned by:** T-047B. **Consumed by:** T-061B, T-062, T-092, T-126, T-129, T-138.

---

## Contract-to-task index

| Contract | Owning task(s) | Primary verification |
|---|---|---|
| RM-ARC-001 | T-005A | T-024, T-113, T-125A, T-138 |
| RM-ARC-002 | T-020A | T-020, T-021, T-128, T-133, T-138 |
| RM-ARC-003 | T-020A | T-021, T-022, T-023, T-026, T-024, T-057, T-066, T-125A, T-138 |
| RM-ARC-004 | T-020A, T-081A | T-022, T-023, T-026, T-057, T-080, T-106, T-125A, T-138 |
| RM-ARC-005 | T-081A | T-030, T-057, T-081, T-083, T-131, T-138 |
| RM-ARC-006 | T-027A | T-030, T-046, T-066, T-135, T-138 |
| RM-ARC-007 | T-027B, T-092 | T-103, T-127, T-129, T-138 |
| RM-ARC-008 | T-029, T-087 | T-086, T-130, T-138 |
| RM-ARC-009 | T-063A, T-072A | T-101, T-102, T-122, T-134, T-138 |
| RM-ARC-010 | T-047A | T-047B, T-062, T-089, T-090, T-132, T-138 |
| RM-ARC-011 | T-057A | T-058, T-116, T-138 |
| RM-ARC-012 | T-060A | T-062, T-126, T-132, T-138 |
| RM-ARC-013 | T-059A, T-089A | T-061B, T-062, T-090, T-137A, T-138 |
| RM-ARC-014 | T-091 | T-092, T-137B, T-138 |
| RM-ARC-015 | T-011, T-017 | T-042, T-044, T-123, T-137, T-138 |
| RM-ARC-016 | T-010, T-014, T-015, T-018 | T-053, T-130, T-138 |
| RM-ARC-017 | T-011 | T-112, T-138 |
| RM-ARC-018 | T-114, T-114B | T-136, T-138 |
| RM-ARC-019 | T-047A, T-051 | T-061B, T-126, T-137A, T-138 |
| RM-ARC-020 | T-110 | T-109B, T-111, T-136, T-138 |
| RM-ARC-021 | T-072, T-083, T-084, T-085 | T-128, T-129, T-138 |
| RM-ARC-022 | T-091A | T-101, T-102, T-103, T-137B, T-138 |
| RM-ARC-023 | T-124 | T-124A, T-137, T-138 |
| RM-ARC-024 | T-109, T-109A | T-109B, T-112, T-136, T-138 |
| RM-ARC-025 | T-047B | T-061B, T-062, T-092, T-126, T-129, T-138 |
