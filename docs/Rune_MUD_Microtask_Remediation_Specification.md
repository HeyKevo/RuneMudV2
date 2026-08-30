# Rune MUD Microtask Remediation Specification

**Document type:** Task-plan correction specification  
**Applies to:** `tasks.zip`, containing `tasks/README.md` and tasks `T-001` through `T-138`  
**Product baseline:** `docs/Rune_MUD_Pre-Alpha_Specification.md`  
**Audience:** Agentic coder revising the microtask package before game implementation begins  
**Status:** Required remediation before the full task queue is executed

---

## 1. Assignment

Revise the existing Rune MUD microtask package so that it can be executed without introducing known runtime contradictions, missing ownership boundaries, or avoidable rework.

This assignment is to modify the task documents only. Do not implement the game, select final balance values, or change the product vision. Preserve all valid `PA-*` requirements and the established product decisions. Add technical contracts only where they are necessary to make the existing product requirements implementable and mutually consistent.

The revised package must:

1. Preserve every existing task ID where practical.
2. Preserve complete coverage of all `PA-*` requirements.
3. Add or amend tasks to own every correction in this document.
4. Update task dependencies, acceptance criteria, verification steps, and README ordering.
5. Keep each implementation task small enough for one focused coding session.
6. Distinguish temporary test fixtures from production-facing content.
7. Produce a final task-plan audit showing that the revised queue is internally consistent.

Do not silently solve a deferred game-design question. Where this document establishes a pre-alpha technical default, keep it replaceable and identify it as a pre-alpha contract rather than a final product rule.

---

## 2. Required Deliverables

Produce the following revised files:

1. Updated `tasks/README.md`.
2. Updated task files affected by this document.
3. New inserted microtasks listed in Section 6.
4. New `tasks/ARCHITECTURE-CONTRACTS.md` containing the normative runtime contracts in Section 4.
5. New `tasks/REMEDIATION-REPORT.md` containing:
   - files added;
   - files changed;
   - task dependencies changed;
   - tasks split;
   - issues resolved;
   - any unresolved product decision that could not be settled from the baseline specification.
6. A revised archive containing the complete task directory.

Do not return only a patch. Return the complete revised task package.

---

## 3. Task Numbering and Ordering

Do not renumber all 138 existing tasks. Insert additional tasks with alphabetical suffixes.

Examples:

```text
T-005
T-005A
T-006
```

```text
T-061
T-061A
T-061B
T-062
```

Update `tasks/README.md` to state:

> Execute tasks in natural task order. A suffixed task follows its base task and precedes the next numeric task. For example, T-061, T-061A, and T-061B all execute before T-062.

All `Depends on` references must use the complete suffixed ID where applicable. A task must not depend on a later task in natural order.

---

## 4. Normative Architecture Contracts

Create `tasks/ARCHITECTURE-CONTRACTS.md` and place the following contracts in it. Affected tasks must cite the relevant `RM-ARC-*` identifiers in an `Architecture contracts` field or in their Invariants section.

### RM-ARC-001 - Authoritative simulation clock

All gameplay-domain time must come from one replaceable simulation clock abstraction.

The clock must support:

- a monotonic current simulation time;
- scheduled callbacks or due-time queries;
- cancellation;
- pause and resume;
- deterministic advancement in headless tests;
- conversion between engine time and domain time at one adapter boundary.

Domain systems must not create independent engine timers for Node respawn, population replenishment, statuses, delayed actions, or metrics windows.

Combat initiative and turns are encounter state, not wall-clock timers. If a world respawn becomes due while its Tile is in combat, the spawn must be deferred until the encounter ends. Pre-alpha combat must not gain unexpected reinforcements from a timer.

Durable timers must save a due time or remaining duration, not an engine timer handle.

### RM-ARC-002 - Atomic perception and Known State commit

Perception must update Known State as an atomic transaction.

Required sequence:

```text
Simulation mutation or Tile entry
-> refresh perception
-> build complete current Known State snapshot
-> commit snapshot with a new version
-> publish one decision boundary containing the change set
-> allow automation to evaluate
```

The runtime must never begin deciding after the first detected object while the rest of the same perception scan is still being published.

A Tile containing an Iron Node and a hostile must therefore expose both known results to the same priority evaluation. Behavior must be determined by rule priority, not event emission order.

`KnownStateSnapshot` must be immutable during a decision cycle and carry a monotonically increasing version or equivalent revision token.

Typed detection events may still exist for trace and UI purposes, but they must be published as part of the committed change set. They must not independently race the decision scheduler before the snapshot commit.

### RM-ARC-003 - Perception refresh lifecycle

A single perception service must own current knowledge of Entities, Nodes, Items, containers, exits, and relevant environmental state.

It must refresh when any input affecting current perception changes, including at minimum:

- entering a Tile;
- Character movement inside a Tile;
- another Entity moving;
- an Entity, Node, Item, or container appearing, disappearing, respawning, or being depleted;
- concealment, invisibility, stealth, or reveal state changing;
- line-of-sight obstruction changing;
- a combat action changing position or visibility;
- lighting or another registered perception modifier changing;
- combat starting or ending when that changes available information.

The service may optimize refreshes, but optimizations must not leave stale targets in Known State.

Current Entity and object knowledge is current-state information, not automation memory. Persistent map discovery is a separate system.

### RM-ARC-004 - Coalesced decision boundaries

Low-level events produced by one authoritative simulation transaction must be coalesced into one automation decision boundary.

For example, one completed gather action may change inventory, Node availability, Skill experience, and Known State. It must not cause four competing automation evaluations against partially updated state.

A decision boundary may contain multiple reasons, but it must evaluate against one committed Known State version.

The trace must record:

- decision-cycle ID;
- Known State version;
- all coalesced trigger reasons;
- rules evaluated;
- selected action or idle result.

### RM-ARC-005 - Rule eligibility and soft-failure fallthrough

At each decision cycle, evaluate rules deterministically in priority order using one Known State snapshot.

A rule is eligible only when:

1. its trigger is active;
2. all conditions pass;
3. required target context exists;
4. the action or called Routine is structurally valid;
5. a side-effect-free availability check reports that it can currently be attempted.

An unavailable higher-priority rule must not be selected. Evaluation continues to the next rule.

If an action is attempted and returns a soft result without producing an authoritative state change, mark that rule as attempted for the remainder of the current decision cycle and continue below it. Do not immediately start a fresh cycle and select the same rule again.

Examples:

```text
Iron Detected -> Mine -> Failed: No Pickaxe
```

The mining rule is skipped for the remainder of that decision cycle, and lower-priority behavior may proceed.

```text
Health < 50% -> Heal -> Unavailable: Insufficient Mana
```

The Heal rule is skipped for the remainder of that decision cycle, and a lower-priority combat action may proceed.

A rule becomes eligible again when a new decision boundary is produced by an authoritative state change or other legitimate trigger.

No rule may execute twice in one decision cycle unless an explicit supported construct requires it. The pre-alpha has no general loop Rune.

### RM-ARC-006 - Action execution lifecycle

Every gameplay action must use one shared lifecycle:

```text
Requested
-> Availability Checked
-> Validated
-> Committed
-> Resolving
-> Completed with ActionResult
```

The availability check must be side-effect free and usable by manual UI and automation rule selection.

Pre-alpha default semantics:

- Before Commit: cancellation or interruption consumes no AP, resource, Item, or limited-use Rune charge.
- At Commit: declared costs and charges are consumed or reserved exactly once.
- After Commit: an interruption returns `Interrupted`; costs are not refunded by default.
- Effects apply atomically at resolution unless an action explicitly declares staged effects.
- Staged/partial effects are not required for pre-alpha.
- An exception becomes an explicit `Failed` result with a reason and trace entry.

Each action definition must declare:

- availability requirements;
- cost policy;
- commit point;
- interruptibility;
- control claims;
- effect definitions;
- result and failure policy.

### RM-ARC-007 - Active action control claims

Manual takeover conflicts must be determined from the currently executing or pending automated action, not only from the kinds of Weaves configured in the Rune Set.

Each action must declare one or more control claims, using an extensible set such as:

- Movement;
- Interaction;
- Combat Action;
- Target Selection;
- Reaction;
- Inventory/Equipment.

A manual command conflicts when its required claims intersect an active or pending automated action's claims.

If claims conflict:

1. accept the manual command;
2. stop the full Automation Runtime at the next safe action boundary;
3. cancel an uncommitted automated action immediately;
4. allow an already committed atomic action to resolve;
5. execute the queued manual command as soon as legal;
6. discard all transient automation execution state.

If claims do not conflict and the selected Rune Set intentionally leaves that capability manual, execute the manual command while unrelated Reflex monitoring remains active.

During the Character's combat turn, manual takeover must preserve remaining legal AP and Movement Allowance after any already committed action resolves. During another combatant's turn, manual ordinary actions remain illegal, but Stop Automation remains available.

### RM-ARC-008 - Movement failure severity

Not every navigation failure is a Movement Stop.

Every movement request must declare its intent/failure severity.

Hard Movement Stop applies only to movement required to advance the active movement objective, including:

- a required cardinal route step;
- return to the configured route start;
- an explicitly declared must-reach movement objective.

Soft movement failure applies by default to movement performed inside a task Routine, including navigating to a Node, chest, Item, or selected interaction target.

Examples:

```text
Route step North -> No North Exit -> Movement Stop
```

```text
Mine Target Routine -> Iron Node unreachable -> Failed: Target Unreachable -> continue
```

A caller may explicitly mark a movement objective as hard, but hardness must be data/configuration, not inferred from all movement actions.

### RM-ARC-009 - Stable identity for authored objects

All player-authored and referenced objects must have immutable internal IDs separate from display names.

Required stable identities include at minimum:

- `WeaveId`;
- `RuneSetId`;
- `RuleId`;
- `RuneInstanceId`;
- content-definition IDs already established by the registry.

Routine calls, Switch Focus exits, Rune Set membership, and all saved references must use stable IDs. Display names may be changed and need not be globally unique.

Required behavior:

- renaming never breaks a reference;
- duplicating creates new IDs;
- saving and loading preserves IDs;
- missing IDs produce structured validation errors;
- deletion of a referenced Weave is blocked in pre-alpha until references are removed;
- the UI lists all referrers when deletion is blocked.

Do not store a Routine or Focus reference by player-facing name.

### RM-ARC-010 - Combat turn authority

The encounter owns one authoritative current actor.

Every ordinary combat action must validate an encounter-issued turn-authority token or equivalent proof that:

- the encounter is active;
- the requesting Entity is the current actor;
- the action is legal in the current phase;
- required AP and Movement Allowance remain.

Reactions are the only pre-alpha exception. A Reaction must validate a live reaction-opportunity token containing its trigger, eligible reactor, legal targets, and expiration rule.

Manual input, enemy AI, and Rune automation must all submit actions through the same authority checks.

A non-current actor cannot perform an ordinary combat action even if a caller directly constructs an action request.

### RM-ARC-011 - Generic ability effect model

Abilities must not require ability-ID-specific resolution branches.

An Ability definition must contain one or more data-defined effects. The pre-alpha effect registry must support at minimum:

- damage;
- healing;
- resource change;
- status application/removal extension point;
- forced movement extension point;
- ordered composite effects.

Exact damage formulas, status catalogues, and forced-movement rules remain provisional. The architecture must nevertheless support them without redesigning the Ability or action pipeline.

Basic Attack, Whirlwind, and Forked Lightning must use the same generic damage effect. Heal must use the generic healing effect. Multi-target behavior comes from target-set resolution plus the same effect application, not special-case loops tied to an ability name.

Adding a new data-defined damaging or healing Ability must not require a new switch branch in the combat resolver.

### RM-ARC-012 - Non-player combat turn driver

A generic non-player combat controller must exist before manual-combat completion is claimed.

It must:

- act only when its Entity owns the current turn;
- request the same legal-choice set used by manual control and Rune automation;
- choose behavior deterministically from data-driven priorities;
- move, act, or End Turn through the shared action layer;
- never branch on a specific enemy definition ID;
- terminate its turn reliably.

Phase 5 may use clearly labeled test-fixture enemy definitions. T-116 later replaces or extends only the content data, not the turn driver.

### RM-ARC-013 - Reaction ownership policy

Rune Sets must explicitly define who controls Reaction opportunities.

Pre-alpha must support at least:

- **Manual Reactions:** prompt the player; automation does not choose the Reaction.
- **Automatic Reactions:** evaluate eligible Reaction Reflexes in priority order; if none produces a legal Reaction, decline without stalling.

A manual Reaction selected under Manual Reactions is nonconflicting and does not stop unrelated automation.

If Automatic Reactions owns the opportunity, the normal manual Reaction prompt is not shown. The player may still stop automation, subject to the opportunity's legal lifetime.

The policy must be visible in the Rune Set UI and preserved in save data.

### RM-ARC-014 - Combat automation snapshot

Combat uses a stable automation configuration snapshot for the encounter.

Rules:

1. If automation is active when combat begins, create the snapshot from the selected Rune Set at encounter start.
2. If combat begins manually and automation is first started during combat, create the snapshot at that moment.
3. Once created, the snapshot remains authoritative until combat ends.
4. Editing a Weave or selecting another Rune Set during combat saves or queues the future configuration but does not alter the current snapshot.
5. Stopping automation discards runtime execution state but does not mutate the encounter snapshot.
6. Restarting automation during the same encounter creates a fresh runtime against the same frozen encounter snapshot.
7. On combat conclusion, discard the snapshot and make queued edits/selections active.

The snapshot stores configuration only. It must not store an instruction pointer, active call stack, or resumable runtime position.

### RM-ARC-015 - Exit knowledge states

Separate visible exit knowledge from discovered destination knowledge.

A Character may know that the current Tile has a North doorway while not yet knowing the destination Tile.

The model and Known State must distinguish at minimum:

- no exit;
- visible/known exit;
- blocked or locked visible exit;
- destination unknown;
- destination known/discovered;
- connection traversed.

The map may show an exit stub leading to unknown space without revealing the destination Tile.

Automation may author or attempt `Move North` when the exit or destination is uncertain. The action resolves against runtime state.

### RM-ARC-016 - Exploration entity occupancy

Entity footprints and dynamic occupancy apply during exploration as well as combat.

Manual movement and automated intra-Tile navigation must not pass through NPCs, enemies, or other blocking Entities unless an explicit capability permits it.

The navigation system may replan around moving Entities. A temporary dynamic blockage is not automatically a hard Movement Stop unless the active movement request is marked hard and cannot make progress under its failure policy.

### RM-ARC-017 - Special transition extensibility

The pre-alpha ordinary Tile graph uses at most one North, South, East, and West connection per Tile.

Do not permanently define every stair, portal, ladder, or future special transition as a purely visual variant of a cardinal exit. Preserve an extension point for non-cardinal or interactive transitions while implementing only the pre-alpha transitions actually required.

The Seal Entrance return portal is a special interaction/transition and must not force a false cardinal direction merely to fit the ordinary exit model.

### RM-ARC-018 - Seal creation transaction

Seal creation must be transactional.

Pre-alpha default:

- staging reserves selected inventory quantities without consuming them;
- cancelling releases the reservation and changes nothing;
- committing Seal creation atomically consumes the staged resources exactly once;
- the exact committed resource set becomes part of the generation identity/influence inputs;
- if generation or persistence fails, the transaction rolls back, resources are restored, and no active Seal is created;
- retrying cannot double-consume or double-refund resources.

Keep the consumption policy replaceable, but use `ConsumeOnSuccessfulCreation` as the pre-alpha policy unless the product owner explicitly changes it.

### RM-ARC-019 - Human turns never auto-expire by no-progress protection

No-progress protection may end or yield an automated or non-player turn. It must not force-end a manually controlled human turn merely because the player is thinking or has not yet submitted an action.

A manual turn ends only through End Turn or another explicit game rule. No manual-turn timeout is part of pre-alpha.

### RM-ARC-020 - Determinism assertions

Determinism requires:

```text
same generation version + same seed + same relevant inputs -> structurally identical result
```

It does not require every distinct input combination to produce a distinct Map.

Changing a relevant input must change the canonical generation identity. A test may require a changed result only when using a controlled fixture constructed to guarantee that the changed input affects selection.

Statistical influence tests must use a seed set or controlled deterministic fixture, not assume that one changed weight must alter one fixed-seed result.

---

## 5. Required Changes to Existing Tasks

### 5.1 README and global task format

Update `tasks/README.md` to:

- include the suffixed-task ordering rule from Section 3;
- cite `tasks/ARCHITECTURE-CONTRACTS.md` as normative;
- require every affected task to list its architecture-contract IDs;
- distinguish `test fixture` from `representative shipping content`;
- prohibit marking a task complete through a fixture when the task claims production-facing behavior;
- require the final audit to validate task dependencies and contract coverage.

Add an optional task field:

```markdown
- **Architecture contracts:** RM-ARC-002, RM-ARC-003
```

### 5.2 T-004 - Layer boundaries

Amend the layer/dependency rules so they structurally enforce:

- Automation may compile against Known State but not world internals.
- Perception may read simulation state and publish Known State.
- Metrics may read events but Automation may not read metrics.
- UI may request actions but may not resolve them directly.
- Manual, AI, and Automation controllers may request actions but never bypass Turn Authority or the Action Pipeline.
- Domain systems may use the simulation clock abstraction but not engine timer APIs directly.

Add dependency tests for those rules.

### 5.3 T-007 - Trace bus

Add fields/support for:

- decision-cycle ID;
- Known State version;
- coalesced trigger reasons;
- action lifecycle stage;
- action control claims;
- turn/reaction authority context;
- configuration snapshot ID where applicable.

Do not expose omniscient values through the player-facing trace channel.

### 5.4 T-011 - Cardinal exits

Modify this task to comply with RM-ARC-015 and RM-ARC-017.

Remove or narrow the claim that stair and portal kinds affect presentation only. Ordinary door, path, tunnel, and bridge variants may remain cardinal presentation types. Preserve a separate special-transition extension point.

Add acceptance tests for:

- visible exit with unknown destination;
- blocked visible exit;
- Seal return portal represented without inventing a cardinal direction.

### 5.5 T-014 and T-015 - Exploration movement and navigation

Apply RM-ARC-016.

T-014 must combine static collision, Tile bounds, and dynamic Entity occupancy for manual movement.

T-015 must account for dynamic blocking Entities and support replanning or a clear soft failure. It must not classify every dynamic obstruction as Movement Stop.

Add an exploration test showing that the Character cannot walk through an NPC and automated navigation routes around a blocking Entity where possible.

### 5.6 T-017 - Discovered connectivity

Apply RM-ARC-015.

Split the current concept of `discovered connection` into:

- visible/known exit from current Tile;
- destination-known state;
- traversed/discovered connection.

The Known Map may show an unexplored exit stub without revealing the destination Tile.

Update T-042 and T-044 to render these states distinctly.

### 5.7 T-020 and T-021 - Perception and Known State

Insert T-019A and make T-020 depend on it. T-020 must use that replaceable line-of-sight query contract instead of depending on the later combat integration task.

T-020 must no longer publish automation decision points object-by-object during one scan.

T-021 must expose immutable, versioned snapshots and a committed change set.

Apply RM-ARC-002, RM-ARC-003, and RM-ARC-004.

Add tests for:

- hostile and Iron detected in one atomic commit;
- object moving out of sight is removed from current Known State;
- concealed actor reveal updates Known State once;
- Node respawn becomes known without leaving/re-entering the Tile;
- multiple mutations in one action produce one decision boundary.

### 5.8 T-024 - Resource Nodes

Make T-024 depend on T-005A and perception-refresh ownership.

Node respawn must use the authoritative simulation clock and emit a world-state change that causes perception to refresh. If the Tile is in combat, defer availability/spawn changes that would add encounter participants or otherwise violate combat isolation until combat ends.

### 5.9 T-027 - Action model

Keep T-027 focused on request/result types and shared routing. Add T-027A for the execution lifecycle.

T-027 and T-027A together must apply RM-ARC-006 and RM-ARC-007.

Do not let action-source type change legality, costs, effects, or progress.

### 5.10 T-029 - Movement actions

Add explicit movement intent/failure policy to the action request or definition.

Required categories:

- route transition;
- route-start return;
- task navigation;
- optional navigation;
- future explicit must-reach objective.

Apply RM-ARC-008. `Navigate To Target` is soft by default.

### 5.11 T-033 and T-043 - Manual target selection UI

T-033 currently requires target selection from Known State but no task owns the player interaction.

Add a player-facing noncombat target-selection/inspection control to T-043 or T-044C. It must support selecting/cycling among known nearby interactables in crowded Tiles, clearly display the selected target, and never expose unknown content.

### 5.12 T-034 - Failure reasons

Add structured categories without turning them into closed enums:

- condition not met;
- unavailable;
- soft action failure;
- interruption/cancellation;
- hard Movement Stop;
- authority rejection;
- structural validation error.

Messages must remain data-driven and character-knowledge safe.

### 5.13 T-045 through T-052 - Encounter and turn core

Add T-047A and make T-049, T-050, T-051, T-052, T-057, T-059, T-061, T-062, T-089, and T-090 depend directly or transitively on it.

T-046 must interrupt or cancel exploration actions using RM-ARC-006, not an action-specific ad hoc mechanism.

T-051 must apply RM-ARC-019. Replace broad no-progress wording with:

- automated or AI turn with no useful legal action -> End Turn;
- automated/AI controller not responding -> watchdog traces and safely ends controller ownership;
- manually controlled human turn -> never force-end for inactivity.

### 5.14 T-053 - Occupancy

Move the Entity footprint foundation to T-018 or otherwise make it shared with exploration. Keep T-053 responsible for combat-specific occupancy legality, adjacency, and pass-through exceptions.

Do not leave Entity blocking as a combat-only feature.

### 5.15 T-055 - Line of sight

Separate the reusable line-of-sight query from its combat integrations.

The base query must exist before T-020 completes. T-055 may then verify:

- combat action requirements;
- target previews;
- combat detection refresh;
- replaceable LOS policy.

### 5.16 T-057 and T-058 - Abilities

Insert T-057A and apply RM-ARC-011.

Remove `Move` and `End Turn` from T-058 as newly authored Ability content. Those are core combat capabilities owned by T-050/T-051. They may expose content metadata to UI/Rune registries, but there must be one action definition, not duplicate implementations.

T-058 must author Basic Attack, Heal, Whirlwind, and Forked Lightning using generic effects.

### 5.17 T-059 and T-061 - Reactions

Reaction opportunities must carry authority tokens per RM-ARC-010.

Split manual prompt presentation from automatic selection. Add explicit Reaction ownership policy through T-089A and Rune Sets.

A manual Reaction prompt must not appear in Automatic Reactions mode. Automatic mode with no eligible rule must decline cleanly. Manual mode must wait for the player and must not be ended by automation no-progress protection.

### 5.18 T-060, T-061, T-062, and T-116 - Enemy turns

Add T-058A and T-060A.

T-058A supplies minimal labeled combat fixture content. T-060A implements the generic non-player turn driver under RM-ARC-012.

T-062 must depend on T-060A and the final T-061 UI split. It may not claim a complete manual encounter if enemies cannot take legal turns and end them.

T-116 remains representative enemy content. Remove any implication that T-116 first creates the generic enemy turn driver. It should provide data definitions and behavior profiles consumed by T-060A.

### 5.19 T-061 - Combat UI split

Split T-061 into session-sized work:

- `T-061` - initiative, current actor, AP, Movement Allowance, and facing display;
- `T-061A` - movement path/reachable-area preview;
- `T-061B` - action target/shape/LOS preview and manual Reaction prompt.

T-062 depends on T-061B.

### 5.20 T-070 and T-071 - Call Routine taxonomy

Remove `Call Routine` from T-070 Action Runes.

`Call Routine` is owned only by T-071 as a call/flow Rune. It returns a Routine result and does not pretend to be a gameplay action.

Change T-071 wording from `named Focus` to stable Focus reference by `WeaveId`, while the UI displays the name.

### 5.21 T-072, T-075, T-076, T-101, T-120, and T-122 - Stable identity

Insert T-072A and apply RM-ARC-009.

Required updates:

- canonical Weave nodes/rules have stable IDs;
- calls and Focus switches reference IDs;
- Rune Sets reference Weave IDs;
- rename preserves references;
- duplicate generates new IDs;
- referenced Weave deletion is blocked until referrers are removed;
- persistence retains IDs;
- missing references are recoverable validation errors.

T-101 must no longer permit a confirmation followed by silent dangling references.

### 5.22 T-074 and T-076 - Premature persistence verification

These tasks occur before persistence is implemented.

Replace `preserved through save and load` acceptance at this stage with model serialization/round-trip or in-memory persistence DTO tests. T-122 owns the final real save/load proof.

Do not create a temporary full save system inside Phase 7.

### 5.23 T-076 and T-102 - Rune Set Reaction policy

Add Reaction ownership mode from RM-ARC-013 to the Rune Set model, loadout manager, and persistence.

The screen must show whether Reactions are Manual or Automatic.

Changing Rune Set during combat must follow RM-ARC-014 rather than silently replacing the live encounter snapshot.

### 5.24 T-079 through T-085 - Decision lifecycle

Apply RM-ARC-002, RM-ARC-004, and RM-ARC-005.

Required changes:

- T-080 consumes committed Known State boundaries, not each low-level detection event independently.
- T-080 coalesces same-transaction triggers.
- T-081 performs a pure availability check before selecting a rule.
- T-081A owns attempted-rule suppression and lower-priority continuation after a soft result with no state change.
- T-083 distinguishes continuation inside the current cycle from scheduling a new cycle.
- T-084 Return performs fresh reevaluation, but must not immediately reselect a rule suppressed in the still-active decision cycle.
- T-085 interruption discards execution position and schedules a new boundary only after the interrupting action changes state or exits.
- T-088 treats a legitimate idle monitoring state as normal and does not repeatedly alert.

### 5.25 T-086 and T-087 - Route and Movement Stop

Apply RM-ARC-008.

Change T-087 from `cannot reach a required movement target` to `cannot reach a movement objective explicitly marked required/hard`.

Add tests:

- unreachable route start -> hard stop;
- absent required North route exit -> hard stop;
- unreachable Iron Node inside Mine Target -> soft failure, no runtime stop;
- temporarily blocked optional target -> soft failure or replan according to action policy.

### 5.26 T-089 and T-090 - Combat authority and Reactions

T-089 must require current-turn authority for each ordinary action.

T-090 must require a valid Reaction opportunity token and the Automatic Reactions policy. Manual policy is handled by T-061B.

Automation and enemy AI must never bypass current actor/Reaction authority simply because they have direct access to the action service.

### 5.27 T-091, T-092, and T-076 - Snapshot/restart behavior

Apply RM-ARC-014.

Clarify:

- stopping automation during combat does not make queued edits active;
- restarting during the same combat uses the same frozen configuration snapshot but starts evaluation fresh;
- selecting another Rune Set during combat queues it for after combat;
- starting automation for the first time during combat creates the snapshot then;
- no execution pointer or old call stack survives stop/restart.

### 5.28 T-092 - Active action conflict detection

Replace `track which capabilities the running Rune Set currently owns` as the conflict authority.

Use action control claims from RM-ARC-007.

A Mine Target Routine that is currently navigating owns Movement even if the Rune Set has no Movement Focus. A manual move at that moment therefore causes full takeover.

Add tests for:

- manual movement with no automated movement action -> Reflexes remain active;
- manual movement while Mine Target is auto-navigating -> full runtime stop;
- manual combat action while automated combat decision owns Combat Action -> full stop and manual control of remaining turn;
- manual inventory action while no automation action claims inventory -> nonconflicting.

### 5.29 T-093 - Gambit accessibility gate

Keep the simple ordered rule builder primary.

Add explicit usability constraints:

- no wires or graph knowledge for common rules;
- no internal IDs, type names, or code syntax exposed;
- each field filters the next field to valid choices;
- the completed row reads as a plain-language sentence;
- unavailable choices explain why;
- Advanced View is not required for starter Weaves.

Split T-093 as listed in Section 6.

The final completion audit must not claim the Gambit-accessibility objective is met solely because the rules can technically be authored. Run the usability procedure in T-102A or report it as not yet validated.

### 5.30 T-098 - Graph editor split

Split T-098 as listed in Section 6. Preserve one canonical model and no second interpreter.

### 5.31 T-101 - Deletion integrity

Apply RM-ARC-009.

In pre-alpha, deletion of a referenced Weave is blocked rather than merely confirmed. The UI must list the Rune Sets and Weaves that reference it. The user must remove those references before deletion.

### 5.32 T-106 - Debug trace

Add display/filter fields for:

- decision-cycle ID;
- Known State version;
- coalesced event reasons;
- attempted/suppressed rule IDs;
- action lifecycle stage;
- turn/reaction authority;
- combat snapshot ID;
- control-claim conflict on manual takeover.

### 5.33 T-109 - Seal generation split

Split T-109 as listed in Section 6.

Use T-108 module data and one deterministic generation stream. Do not mix population randomness into topology in a way that makes unrelated content additions reorder the Map topology unless that behavior is explicitly intended.

### 5.34 T-110 and T-111 - Determinism and influence tests

Apply RM-ARC-020.

Replace T-110 acceptance `Changing any relevant input changes the result` with:

- changing a relevant input changes the canonical generation identity;
- the same canonical identity recreates the same result;
- a controlled fixture proves an input can affect output;
- no universal one-input-one-different-map assertion.

T-111 statistical influence verification must compare a deterministic seed set or use a controlled module pool where the influence is guaranteed to affect eligibility/weights. Do not require one fixed seed to change merely because a weight changed.

### 5.35 T-113 - Population and authoritative time

Make T-113 depend on T-005A and the generic fixture/content foundation needed to instantiate enemies.

Respawn/replenishment must use the simulation clock and refresh perception. Do not spawn new combatants into an active encounter. Apply due population changes after combat or under a future explicit rule.

### 5.36 T-114 - Seal transaction and task split

Split T-114 as listed in Section 6 and apply RM-ARC-018.

Add tests for:

- staging reserves but does not consume;
- cancel releases reservation;
- successful creation consumes exactly once;
- generation failure refunds and creates no Seal;
- retry neither double-consumes nor double-refunds;
- committed influence inputs are stored in generation identity.

### 5.37 T-120 through T-125 - Persistence and time

T-120 must persist stable authored-object IDs and durable timer values.

T-122 must verify ID references, rename safety, blocked deletion integrity, selected Reaction policy, and queued Rune Set selection where applicable.

T-123 must restore visible exits and discovered destinations as separate states.

Add T-124A for player-facing save/load controls and feedback.

T-125 must compute rates against the authoritative simulation/session clock and remain unavailable to Known State and Rune selectors.

### 5.38 Player-facing character management UI

Add T-044A, T-044B, and T-066A.

The pre-alpha must provide a supported player-facing path to:

- inspect inventory quantities;
- equip and unequip the Pickaxe;
- inspect equipped Items;
- inspect Skill progression;
- inspect owned/unlocked Runes and limited-use counts;
- distinguish an unavailable Rune and its reason.

Do not rely on a debug command to satisfy manual gameplay or No Pickaxe acceptance scenarios.

### 5.39 Long-running automation

Add T-125A.

The soak test must use deterministic simulation steps rather than a vague wall-clock wait. It must cover repeated Tile transitions, soft failures, Node respawn, combat entry/exit, rule evaluation, trace buffering, and event subscriptions.

At minimum verify:

- no repeated soft-failure starvation;
- no unbounded trace growth;
- no growth in active event subscriptions across cycles;
- no stale target retained after loss/concealment;
- no timer drift from independent clocks;
- automation remains responsive to Stop;
- memory growth stays within a documented expected bound for the chosen engine/runtime.

---

## 6. Required New and Split Tasks

Create the following tasks. Equivalent splits are acceptable only if the same ownership, order, and acceptance coverage are preserved.

When splitting an existing broad task, retain this scope in the base task:

- **T-061:** initiative strip, current actor, AP, Movement Allowance, and facing display.
- **T-093:** one Gambit-like rule row, its data binding, and plain-language rendering.
- **T-098:** graph canvas rendering, selection, pan, and zoom.
- **T-109:** deterministic selection of a connected module topology before spatial placement and validation.
- **T-114:** `SealCreationDraft` or equivalent transaction model, inventory reservation, and cancellation before commit.

The suffixed tasks complete the remaining scope.

### T-005A - Authoritative game clock

**Depends on:** T-005  
**Architecture contracts:** RM-ARC-001

Implement the domain clock abstraction, deterministic test advancement, pause behavior, and timer scheduling contract. Add a static/dependency check preventing domain use of engine timer APIs outside the adapter.

### T-019A - Spatial line-of-sight query foundation

**Depends on:** T-019, T-010, T-018  
**Architecture contracts:** RM-ARC-002, RM-ARC-003

Implement the replaceable position-to-position line-of-sight query against Tile collision needed by perception. This task owns only the reusable spatial query. T-055 later integrates it with combat actions, previews, and combat visibility.

### T-020A - Perception refresh and atomic Known State commit

**Depends on:** T-020, T-005A, T-019A  
**Architecture contracts:** RM-ARC-002, RM-ARC-003, RM-ARC-004

Own refresh triggers, immutable snapshots, versioning, atomic commit, and coalesced change publication. Change T-021 to depend on T-020A.

### T-027A - Action execution lifecycle and control claims

**Depends on:** T-027  
**Architecture contracts:** RM-ARC-006, RM-ARC-007

Own availability checks, commit points, atomic resolution, cost/charge policy, interruption behavior, and control claims. Change T-028 through T-034 to depend directly or transitively on T-027A.

### T-044A - Inventory and equipment UI

**Depends on:** T-041, T-022, T-023, T-032

Provide inventory inspection, Item details, equip/unequip, stack counts, and visible Pickaxe state through the shipped client.

### T-044B - Character and Skill UI

**Depends on:** T-044A, T-026

Provide Character statistics and Skill progress inspection through the shipped client. Rune ownership remains owned by T-066A because the Rune ownership model does not exist yet at this point in the queue.

### T-044C - Noncombat target selection and inspection

**Depends on:** T-043, T-021, T-033

Provide player-facing target selection/cycling from Known State for crowded Tiles and clear selected-target feedback.

### T-047A - Combat turn and Reaction authority

**Depends on:** T-047  
**Architecture contracts:** RM-ARC-010, RM-ARC-019

Implement current-actor authority and Reaction opportunity tokens. Make later combat actions depend on it.

### T-057A - Generic ability effect model

**Depends on:** T-057, T-028  
**Architecture contracts:** RM-ARC-011

Implement generic effects and composite resolution. T-058 depends on T-057A.

### T-058A - Combat test-fixture content

**Depends on:** T-058, T-019, T-020A

Create clearly labeled fixture Entities and data-driven behavior profiles sufficient to exercise Phase 5. They are not the final representative content and must not be referenced by hard-coded gameplay branches.

### T-060A - Non-player combat turn driver

**Depends on:** T-060, T-058A, T-047A  
**Architecture contracts:** RM-ARC-012

Implement the generic deterministic AI turn driver. T-062 depends on T-060A.

### T-061A - Combat movement and facing preview

**Depends on:** T-061, T-050, T-053, T-054

Own reachable area, path preview, remaining movement, occupancy feedback, and destination facing.

### T-061B - Combat action, target, LOS, and Reaction UI

**Depends on:** T-061A, T-055, T-056, T-059

Own action cost/target preview, target patterns, LOS feedback, and manual Reaction prompt. T-062 depends on T-061B.

### T-066A - Rune collection and charge UI

**Depends on:** T-066, T-044B

Provide player-facing inspection of owned, unlocked, unavailable, and limited-use Runes, including acquisition source, availability reason, and remaining charges. This is a collection/status screen, not the Weave authoring palette owned by T-096.

### T-072A - Stable identity and reference integrity

**Depends on:** T-072  
**Architecture contracts:** RM-ARC-009

Implement immutable IDs, ID-based calls/switches/membership, duplicate semantics, rename safety, missing-reference errors, and referenced-deletion blocking.

### T-081A - Decision-cycle fallthrough and soft-failure suppression

**Depends on:** T-081, T-020A, T-027A  
**Architecture contracts:** RM-ARC-004, RM-ARC-005

Implement decision-cycle IDs, rule-attempt tracking, no same-cycle reselection after a soft result, lower-priority continuation, and new-cycle reset on authoritative state change. T-082 through T-088 depend on this task where applicable.

### T-089A - Reaction ownership policy

**Depends on:** T-089, T-076, T-059  
**Architecture contracts:** RM-ARC-013

Implement Manual versus Automatic Reaction control and update Rune Set data/UI contracts. T-090 depends on T-089A.

### T-093A - Simple rule list interaction and lifecycle

**Depends on:** T-093, T-072A

Own rule insertion, deletion, enable/disable, drag/reorder, Weave lifecycle operations, and plain-language row rendering.

### T-098A - Graph node and connection editing

**Depends on:** T-098

Own node CRUD, connection creation/removal, entry-point editing, and graph interaction behavior not owned by the base rendering task.

### T-098B - Graph/rule synchronization

**Depends on:** T-098A, T-094

Own live synchronization with the canonical model, advanced-only detection, and no-data-loss transitions between views.

### T-102A - Gambit accessibility verification

**Depends on:** T-102, T-097

Define and run a usability smoke test after the simple builder, parameter editor, validation presentation, and Rune Set manager exist. At minimum, a tester unfamiliar with the implementation should be able to create:

```text
Self HP < 50% -> Heal
Enemy Detected -> Attack Nearest
```

without opening Advanced View, reading external documentation, seeing internal IDs, or wiring graph ports. Record observed confusion and incomplete steps. If no independent tester is available, mark the usability requirement unverified rather than passing it by assertion.

### T-109A - Module placement and socket compatibility

**Depends on:** T-109

Own spatial placement, variable geometry, compatibility rules, reciprocal sockets, and overlap rejection.

### T-109B - Generated Map validation and deterministic topology tests

**Depends on:** T-109A

Own reachability, dangling-exit detection, structural identity comparison, and reproducibility tests.

### T-114A - Seal influence preview UI

**Depends on:** T-114, T-111, T-041

Own staged-resource presentation, predicted influence, reservation feedback, and cancellation before commit.

### T-114B - Seal creation commit, entry, and rollback

**Depends on:** T-114A, T-109B, T-112  
**Architecture contracts:** RM-ARC-018

Own atomic creation, resource consumption, failure rollback, active Seal creation, and entry.

### T-124A - Player save/load flow

**Depends on:** T-124

Provide player-facing Save, Load, save failure feedback, corrupt-save feedback, last-save status, and automation-off-on-load presentation.

### T-125A - Long-run automation soak

**Depends on:** T-125, T-113, T-089, T-107  
**Architecture contracts:** RM-ARC-001, RM-ARC-004, RM-ARC-005

Run a deterministic long-session simulation and verify the conditions in Section 5.39.

### T-137A - Scenario M: Reaction ownership

**Depends on:** T-137, T-089A, T-061B

Verify Manual Reactions prompt the player while unrelated automation remains active, Automatic Reactions choose deterministically, and Automatic mode cleanly declines when no Reaction rule is eligible.

### T-137B - Scenario N: Combat edit, stop, and restart snapshot

**Depends on:** T-137A, T-091, T-092

Verify:

1. combat begins with automation and creates a snapshot;
2. a combat Weave is edited;
3. manual takeover stops automation;
4. automation restarts during the same encounter;
5. the fresh runtime still uses the frozen encounter snapshot;
6. combat ends;
7. the queued edit becomes active afterward.

T-138 depends on T-137B.

---

## 7. Acceptance Scenario Amendments

### T-126 - Fully manual play

Add:

- equip and unequip the Pickaxe using player-facing UI;
- select among multiple known interactables in one Tile;
- complete a combat where non-player actors take turns through the shared action layer;
- verify no no-progress watchdog ends the human turn.

### T-127 - Manual movement with automated Reflexes

Add both cases:

1. No automated movement action is active; manual movement does not stop unrelated Reflexes.
2. Mine Target is currently auto-navigating; manual movement conflicts with active Movement claim, stops the runtime, and then executes.

### T-128 - Full automated route

Require the initial Tile perception scan to commit atomically. Place both an Iron Node and a higher-priority hostile in the Tile and verify the hostile Reflex wins regardless of detection enumeration order.

### T-129 - Manual takeover and restart

Verify no instruction pointer or Routine position resumes. If the takeover happens during a committed combat action, finish only that atomic action, preserve remaining turn resources, stop automation, and hand control to the player.

### T-130 - Movement Stop

Add a contrasting soft-navigation case: an unreachable Iron Node inside Mine Target must not stop automation.

### T-131 - Soft task failure

Verify:

- `No Pickaxe` is attempted at most once in one decision cycle;
- the same failed Reflex does not immediately retrigger;
- lower-priority movement proceeds;
- after the Pickaxe is equipped and Known State/inventory changes, a new cycle allows mining again;
- insufficient Mana similarly falls through to a lower-priority combat rule.

### T-132 - Tactical automated combat

Verify current-turn authority rejects an out-of-turn ordinary action from manual, AI, and automation callers. Verify enemy turns execute and terminate.

### T-133 - Hidden combatant initiative

After reveal, require atomic Known State refresh and verify the actor becomes selectable only after the committed reveal update.

### T-134 - Rune validation

Add stable-reference tests:

- rename a called Routine; caller remains valid;
- duplicate it; duplicate receives a new ID;
- attempt to delete the referenced original; deletion is blocked and referrers are listed.

### T-135 - Limited-use Rune

Verify charge consumption occurs exactly once at action Commit. A pre-commit cancellation or failed availability check consumes no charge.

### T-136 - Seal creation

Verify the full transaction:

- staging reserves resources;
- cancel returns them;
- successful creation consumes exactly once;
- forced generation failure rolls back;
- same identity recreates the same Map;
- a changed input changes identity, but the test does not universally require a different Map unless the fixture guarantees it.

### T-137 - Save and reload

Add:

- authored stable IDs survive;
- Routine/Focus references survive rename;
- Reaction ownership policy survives;
- visible exits with unknown destinations remain correctly distinct;
- durable respawn timer state restores through the simulation clock;
- save/load is exercised through player-facing controls.

---

## 8. Task Size Corrections

The following existing tasks are too broad to remain single implementation sessions and must be split as specified in Section 6:

- T-061;
- T-093;
- T-098;
- T-109;
- T-114.

T-138 may remain one audit task because it is primarily verification and reporting, but its scope must explicitly enumerate the revised scenarios and architecture contracts.

For every split:

- preserve the original `PA-*` requirement coverage across the resulting files;
- do not duplicate implementation ownership;
- make each acceptance list independently completable;
- point downstream dependencies to the final required split task, not merely the base task.

---

## 9. Dependency Corrections

At minimum, update dependencies as follows:

```text
T-005A -> after T-005, before all timed systems
T-019A -> after T-019; T-020 depends on T-019A
T-020A -> after T-020; T-021 depends on T-020A
T-027A -> after T-027; T-028 and later actions depend on it
T-047A -> after T-047; later combat actions depend on it
T-057A -> after T-057; T-058 depends on it
T-058A -> after T-058
T-060A -> after T-060 and T-058A; T-062 depends on it
T-061B -> final combat UI prerequisite for T-062
T-072A -> after T-072; references, Rune Sets, editing, and persistence depend on it
T-081A -> after T-081; result/exits/interruption depend on it
T-089A -> after T-089; T-090 depends on it
T-109B -> final generation prerequisite for creation commit
T-114B -> final Seal creation prerequisite for Seal acceptance scenario
T-124A -> after T-124; save/reload scenario depends on it
T-125A -> after T-125; acceptance scenarios should run after it
T-137B -> final scenario before T-138
```

Remove any claim that an early task has proven final save/load behavior before T-120 through T-124 exist. Use model/DTO round-trip tests in earlier phases.

Where a UI or test needs representative data before Phase 11, create an explicitly named fixture through T-058A or a local test fixture. Do not quietly create production content that Phase 11 later replaces.

---

## 10. Completion Audit Changes

Update T-138 to verify every `RM-ARC-*` contract in addition to the `PA-*` requirements.

T-138 must include named evidence for:

1. Atomic initial Tile observation.
2. Coalesced decision boundaries.
3. Soft-failure fallthrough without starvation.
4. Perception refresh after movement, reveal, target loss, and respawn.
5. One authoritative simulation clock.
6. Action commit/cancellation/charge semantics.
7. Active-action control-claim manual takeover.
8. Global exploration Entity blocking.
9. Current-actor and Reaction authority rejection tests.
10. Data-defined generic Ability effects.
11. Stable authored IDs and reference-safe rename/delete.
12. Manual versus Automatic Reaction policy.
13. Frozen combat snapshot through stop/restart.
14. Hard route failure versus soft task navigation failure.
15. Visible exit versus unknown destination behavior.
16. Transactional Seal resource consumption and rollback.
17. Human turns not ended by no-progress protection.
18. Correct determinism assertions.
19. Player-facing inventory/equipment/Rune/save-load flows.
20. Long-run automation soak result.
21. Gambit-style usability result or explicit unverified status.

The audit must fail if any contract is merely asserted without a test, client demonstration, structural check, or clearly documented manual verification appropriate to that contract.

---

## 11. Automated Task-Package Validation

Before returning the revised package, run a validation pass over the task Markdown files.

Verify:

- every task ID is unique;
- every dependency resolves;
- no task depends on a later task in natural order;
- every `PA-*` requirement from the baseline specification remains covered;
- every `RM-ARC-*` contract is referenced by at least one implementation task and T-138;
- no implementation concern is owned by two conflicting tasks;
- `Call Routine` is defined in only one Rune category;
- Move and End Turn have only one canonical action implementation each;
- no task stores Weave references by display name;
- no task defines Entity collision as combat-only;
- no task requires every changed generation input to produce a different Map;
- no early task claims final persistence verification before Phase 12;
- all new tasks appear in README phase lists and full ordered list.

Record the validation results in `tasks/REMEDIATION-REPORT.md`.

---

## 12. Definition of Done

This remediation is complete when:

1. The revised task package contains every correction in this document.
2. All task dependencies form a valid natural-order DAG.
3. The queue remains complete against all baseline `PA-*` requirements.
4. The new runtime contracts are explicit and assigned to tasks.
5. Soft failures cannot starve lower-priority rules.
6. Perception and Known State cannot expose partial scans or stale targets.
7. Actions have one commitment/interruption model.
8. Combat has authoritative turn and Reaction ownership.
9. Abilities can produce effects without ability-ID-specific code.
10. Weave references survive rename and cannot silently dangle.
11. Manual takeover is based on active action claims.
12. Movement Stop is limited to explicitly hard movement objectives.
13. Seal creation consumes/refunds resources transactionally.
14. Required player-facing management UI is represented in the queue.
15. Long-running automation and Gambit usability have explicit validation tasks.
16. No game code was implemented as part of this task-plan remediation.

---

*End of document.*
