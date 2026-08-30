# Rune MUD Task-Package Second-Pass Remediation Report

**Package status:** Updated and ready for renewed review/execution planning  
**Authoritative product source:** `docs/Rune_MUD_Pre-Alpha_Specification.md`  
**Normative technical source for this task package:** `ARCHITECTURE-CONTRACTS.md`  
**Scope:** Task documents and package governance only. No game code, product specification, balance data, or automated concept-art workflow was added or modified.

## 1. Purpose of this pass

This pass corrected semantic conflicts found after the first remediation. The package already had complete requirement traceability, but several individually valid tasks could still combine into incompatible implementations. The second pass establishes one authoritative contract for each affected runtime behavior and updates task ownership, dependencies, acceptance criteria, scenarios, and the completion audit accordingly.

## 2. Current package summary

| Item | Current state |
|---|---:|
| Ordered implementation tasks | 173 |
| New tasks added in this pass | 6 |
| Existing task files revised in this pass | 72 |
| Governance files revised in this pass | 2 (`README.md`, `ARCHITECTURE-CONTRACTS.md`) |
| Tasks removed | 0 |
| Normative architecture contracts | 25 |
| Pre-alpha `PA-*` requirements covered | 221 of 221 |
| Acceptance scenarios | 14 (A through N) |
| Automated concept-art workflow | Excluded by design |

Every pre-existing task ID remains present. New work uses suffix task IDs so natural execution order is preserved without renumbering the package.

## 3. New tasks added

| Task | Purpose |
|---|---|
| `T-027B` | Define extensible action control claims independently from the action registry, so manual takeover is based on the active action rather than configured Weave categories. |
| `T-032A` | Provide the shared `Engage` action that starts combat through both manual play and Rune automation. |
| `T-047B` | Accept an off-turn player combat command as one transient pending intent without bypassing turn authority. |
| `T-059A` | Define default Manual Reaction ownership and route each Reaction opportunity to exactly one controller. |
| `T-063A` | Introduce stable authored-object identity primitives before Runes may store Weave or Rune Set references. |
| `T-091A` | Define how edits to an active exploration configuration apply at a safe runtime boundary. |

## 4. New architecture contracts

Five contracts were added to resolve behavior that was previously implicit or contradictory.

### `RM-ARC-021` — Weave activation, Routine return, and interruption

Distinguishes:

- normal synchronous Routine return to a caller result branch;
- transient execution cursors required by an uninterrupted multi-step Routine;
- discarded continuation state after a Reflex interruption or Automation Stop;
- permitted transient route objective/cursor state during one runtime;
- forbidden persistence or restoration of activation cursors.

This allows Routine results to be branchable without restoring an interrupted or stopped instruction pointer.

### `RM-ARC-022` — Live configuration application

Defines when an edit becomes active:

- immediately saved while automation is Off;
- safe-boundary automatic restart for a selected exploration configuration;
- no runtime effect for unrelated or display-name-only edits;
- queued application after combat for changes covered by the frozen combat snapshot.

### `RM-ARC-023` — Pre-alpha save boundary

Makes the pre-alpha save rule singular and testable:

- saves are allowed only when no combat encounter is active;
- combat/runtime/transient command state is never serialized;
- load restores exploration with automation Off and the selected Rune Set preserved;
- an application closed during combat returns to the latest valid out-of-combat save.

### `RM-ARC-024` — Tile graph and scene-space independence

Confirms that a generated Map is a graph of MUD-room-style Tile scenes. Variable-size Tiles do not need global geometric packing or non-overlap in one continuous plane. Connections use directional sockets and local transition anchors; the map display is an abstract graph presentation.

### `RM-ARC-025` — Manual command acceptance and deferred combat intent

Reconciles full manual authority with fixed Initiative:

- a player command issued off-turn is accepted as one pending input intent;
- it reserves no AP, Movement Allowance, resource, Item, or Rune charge;
- it may be replaced or cancelled;
- it is revalidated at the beginning of the Character's turn;
- a legal pending manual command runs before automatic ordinary-action selection and triggers full takeover when it conflicts;
- a direct out-of-turn `ActionRequest` remains rejected by Turn Authority;
- Reaction opportunities remain governed separately.

## 5. Runtime contradictions resolved

### 5.1 Rule availability versus observable soft failure

The task set now distinguishes:

- **addressability/eligibility failures**, such as no known target, which prevent rule selection; and
- **mutable execution prerequisites**, such as no Pickaxe, insufficient Mana, zero charges, cooldown, unreachable task target, or absent required route exit, which must produce a typed, visible action result.

A softly failed rule is suppressed for the remainder of the current decision cycle so lower-priority rules can proceed. It becomes eligible again only after a legitimate new decision boundary.

### 5.2 Routine result branches versus fresh reevaluation

A normal, uninterrupted `Call Routine` may return a result to its caller and take the corresponding result branch exactly once. A higher-priority Reflex interruption discards displaced continuation frames. On Reflex return, the current Focus starts a fresh evaluation using current Known State rather than resuming the old call site.

### 5.3 Truthful post-Commit action results

An atomic action that reaches Commit consumes costs exactly once, finishes its effect, and reports its real `Success` or `Failed` result. A later control transfer interrupts the owning Weave activity, not the already completed action. `Interrupted` is reserved for pre-Commit interruption unless a future staged action explicitly defines partial-effect semantics.

### 5.4 Manual and automated combat initiation

Both input sources now use one shared `Engage` action:

- manual target/command UI may request Engage;
- a Hostile Detected rule may request Engage through an Action Rune;
- Engage validates current known target and hostility/context, then requests the normal encounter transition;
- combat Abilities remain unavailable until an encounter exists.

### 5.5 Off-turn player commands

The package no longer alternates between “reject the command” and “manual commands are never rejected.” The input layer accepts one pending manual intent, while the action layer continues to enforce current-actor authority. The intent is revalidated when the Character's turn begins.

### 5.6 Default and mixed Reaction ownership

Manual Reactions are now the default when automation is Off, no Rune Set is selected, or a selected set does not explicitly own automatic Reactions. Every Reaction opportunity is routed to exactly one owner: Manual or Automatic. Human Reaction prompts are never ended by a no-progress watchdog.

### 5.7 Active-action-based manual takeover

Conflicts are based on the claims of the active or pending automated action—not merely on whether a Rune Set contains a Movement or Combat Weave. Thus manual movement correctly conflicts with a mining Routine currently auto-navigating even when no Movement Focus is configured.

### 5.8 Live editing outside combat

An edit to the selected exploration configuration requests a safe-boundary runtime restart. Transient execution state is discarded and the updated configuration starts from current Known State. Combat retains its frozen snapshot and queues applicable changes until the encounter ends.

### 5.9 Combat snapshot lifecycle

The frozen combat configuration is preserved through:

- edits;
- stopping automation;
- restarting automation during the same encounter;
- Rune Set selection changes queued for after combat.

The current encounter never switches to a newly edited combat configuration mid-fight.

### 5.10 Save/load boundary

Pre-alpha saves are disabled for the entire active encounter, including turn boundaries and Reaction windows. Pending manual intents, runtime cursors, combat snapshots, Initiative, AP, Movement Allowance, and queued post-combat selection are transient and excluded from persistence.

### 5.11 Stable authored identities

Weaves, Rune Sets, rules, Rune instances, and authored references use immutable IDs rather than display names. Renaming does not break callers. Referenced deletion is blocked with referrers listed. Import/duplication must remap IDs deliberately rather than silently aliasing existing content.

### 5.12 Rune Set deletion lifecycle

Deletion is blocked while a Rune Set is selected, active, frozen in the current combat snapshot, or queued for post-combat activation. The player must select/queue another set or stop/clear the relevant state before deletion.

### 5.13 Known State refresh coverage

The Known State owner now refreshes both perceived world state and Character-owned state, including:

- health and action resources;
- inventory, equipment, and container contents;
- Skills and statuses;
- ability availability/cooldowns;
- Rune ownership and charges;
- movement, reveal, concealment, LOS, appearance/disappearance, respawn, and combat position changes.

### 5.14 Combat turn ownership and non-player turns

One Turn Authority service owns ordinary action legality. Only the current Initiative actor may submit an ordinary `ActionRequest`; Reactions are the explicit exception. A generic deterministic non-player turn driver receives a turn, selects from legal shared actions, acts or intentionally passes, and ends the turn.

### 5.15 Generic Ability effects

Abilities now compose registered generic effects rather than relying on identity-specific resolver branches. The representative effects include damage, healing, status application/removal, resource modification, forced movement, multiple target handling, and ordered effect resolution.

### 5.16 Tile exits and discovery

The tasks preserve separate states for:

- a visible/known exit;
- an unknown destination;
- a known destination;
- a traversed connection.

A visually obvious doorway may therefore be available without revealing where it leads.

### 5.17 Tile generation geometry

Procedural generation no longer requires variable-size Tile scenes to be packed into a global non-overlapping coordinate plane. It connects independent Tile scenes through compatible sockets and transition anchors, consistent with the MUD-room Tile model.

### 5.18 Seal creation transaction

Seal creation now has an explicit transaction:

- reserve staged resources;
- preview without consuming them;
- cancel and release reservation;
- commit exactly once on successful creation;
- roll back inventory and partial Seal state on failure;
- make retry idempotent.

### 5.19 Stop semantics

“Immediate Stop” now means immediate transition to a `Stopping` state:

- no new automated action may begin;
- an uncommitted action is cancelled without cost;
- a committed atomic action finishes truthfully;
- the runtime then becomes Off;
- UI reflects `Stopping` until the safe boundary completes.

### 5.20 Scenario consistency

Scenario B is split into two explicit outcomes:

- nonconflicting manual movement leaves assisted automation active;
- movement that conflicts with an active automated Movement claim performs full takeover and leaves automation Off.

Acceptance no longer requires automation to remain active through both cases.

## 6. Dependency and ownership corrections

The revised package makes foundational contracts available before consumers:

- `T-063A` precedes `T-071`, eliminating the stable-ID cycle.
- `T-027B` precedes the action registry and takeover consumers.
- `T-047B` precedes combat UI, manual combat, takeover, and acceptance scenarios.
- `T-059A` precedes Reaction UI and manual combat.
- `T-091` precedes tasks that require a combat snapshot.
- `T-098A` is an explicit dependency of typed connection interaction.
- `T-109B` is an explicit dependency of generated Entrance reachability verification.
- Earlier UI tasks use labeled fixtures or interfaces rather than silently requiring later representative content.

The package validator confirms that every declared dependency exists and no declared dependency points forward in natural suffix-aware order.

## 7. Player-facing and validation corrections

The package now explicitly owns:

- immediate gameplay-HUD Start and Stop controls;
- inventory and equipment management;
- Character and Skill inspection;
- Rune ownership and limited-use charge inspection;
- noncombat target selection and Engage;
- save/load controls;
- small-Tile camera clamping/masking behavior;
- Gambit-style usability testing with an honest `Passed`, `Failed`, or `Unverified - Independent Tester Unavailable` result.

An unavailable independent usability tester does not block recording completion of the validation task, but it also cannot be represented as a passed usability result. T-138 must carry the Unverified status honestly.

## 8. Validation performed on the package

The final package is checked for:

- unique task IDs;
- complete and suffix-aware dependency resolution;
- no declared forward dependencies;
- complete `PA-*` coverage with no nonexistent requirement references;
- complete architecture-contract coverage with no nonexistent contract references;
- explicit T-138 evidence for all contracts;
- README ordering and count consistency;
- required task sections;
- no acceptance criterion relying on a later task;
- exclusion of the automated concept-art workflow;
- preservation of the manual-control, turn-based-combat, MUD-room Tile, Known State, and extensibility invariants;
- out-of-combat-only save behavior;
- stable identity and active-action claim ordering;
- nonduplicated `Call Routine`, Move, and End Turn ownership;
- observable soft failures and hard Movement Stop behavior;
- graph-editing and generation-validation dependency integrity;
- deferred manual command authority behavior;
- honest external usability validation status.

The exact machine-readable validation result is recorded below after packaging validation.

## 9. Remaining deferred product decisions

This task-package remediation intentionally does not decide deferred product design, including final:

- combat formulas and balance;
- death and defeat consequences;
- automation capacity values;
- complete Rune, Ability, Skill, Attribute, Item, enemy, Biome, and Seal catalogues;
- final LOS, cover, facing, flanking, and backstab formulas;
- final Seal lifetime/repopulation economy;
- final art and automated concept-art workflow.

The task queue must preserve replaceable seams for those decisions rather than embedding temporary pre-alpha values into foundational contracts.

## 10. Completion statement

This pass updates the task package only. It does not assert that the game is implemented or that every deferred product decision is complete. T-138 remains the independent completion gate and requires executable evidence rather than architectural assertion.

---

## Final package validation result

```text
Task files: 173
Unique task IDs: 173
Architecture contracts: 25
PA-* requirements in baseline: 221
PA-* requirements covered: 221
Acceptance scenarios: 14
Validation checks run: 38
Validation failures: 0
```

The validation includes structural, traceability, dependency-order, contract-ownership, scenario, persistence-boundary, and targeted semantic-regression checks. It does not replace implementation-time verification or the completion audit in `T-138`.
