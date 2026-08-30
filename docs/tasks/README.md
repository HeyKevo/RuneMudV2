# Rune MUD Pre-Alpha — Ordered Task Package

This directory decomposes `docs/Rune_MUD_Pre-Alpha_Specification.md` into **173 ordered implementation tasks**. It includes the second-pass runtime remediation needed to make the action, combat, Rune, Weave, manual-control, generation, and persistence contracts agree.

The automated concept-art workflow is intentionally **not** part of this package.

## Authority and precedence

Use the following precedence when implementing a task:

1. `docs/Rune_MUD_Pre-Alpha_Specification.md` — authoritative product requirements.
2. `ARCHITECTURE-CONTRACTS.md` — normative pre-alpha technical interaction contracts that reconcile cross-system behavior.
3. The assigned `T-*.md` task — scoped implementation and verification instructions.
4. Existing implementation — preserve it unless it conflicts with a higher authority.

Do not alter the product specification to make implementation easier. If a genuine contradiction remains, stop that task and report the exact conflicting requirement/contract references.

## Task ordering

Execute tasks in **natural task order**. A suffixed task follows its base task and precedes the next number: `T-047`, `T-047A`, `T-047B`, then `T-048`.

Every declared dependency points to an earlier task in this ordering. Do not parallelize tasks merely because they are in the same phase; parallelize only when their declared dependencies and shared ownership boundaries make it safe.

## Per-task workflow

1. Invoke `/implement-spec-task <task-id>`.
2. Read every cited `PA-*` requirement in the pre-alpha specification.
3. Read every cited `RM-ARC-*` contract in `ARCHITECTURE-CONTRACTS.md`.
4. Inspect the existing implementation and tests before editing.
5. Implement only the assigned scope; preserve each **Out of scope** boundary.
6. Run every verification named by the task and record real results.
7. Check each acceptance criterion only when evidence exists.
8. Run `/spec-compliance-review` at phase boundaries and after Phases 5, 7, 10, 12, and 13 at minimum.

## Completion semantics

- A task is complete only when implementation exists, all applicable acceptance criteria have evidence, and the stated verification actually ran.
- `T-102A` is the sole planned exception for external availability: it may complete with `Unverified - Independent Tester Unavailable` only when the required procedure, reason, owner, and follow-up condition are recorded. It must not be represented as Passed.
- Test fixtures prove infrastructure only. A production-facing behavior cannot be declared complete solely through fixture content.
- An integration task may be larger than a normal microtask, but it must still return one coherent, reviewable result and all named evidence.

## Core runtime rules that must not drift

- One shared action pipeline serves manual input, non-player behavior, and Rune automation.
- Automation evaluates one immutable Known State version per decision cycle.
- Mutable prerequisites such as no Pickaxe, insufficient Mana, zero charges, or cooldown produce observable typed action results; they are not silently filtered out.
- Soft failures suppress the attempted rule for the current decision cycle and fall through. Required route failure is a hard Movement Stop.
- A committed atomic action completes with its real result; a later takeover interrupts the owning Weave activity, not the completed action result.
- Focus, Reflex, and Routine activations have transient runtime state only. Stopped/interrupted frames are never resumed or persisted.
- Player commands are always accepted at the command layer. Off-turn ordinary combat input becomes one transient pending intent, then revalidates and executes only when turn authority permits it.
- Combat configuration is frozen per encounter. Outside combat, active behavior edits apply through a safe automatic restart.
- Pre-alpha saves are permitted only outside combat and never contain runtime, encounter, snapshot, queue, or pending-command state.
- Generated Maps are graphs of independent MUD-room-style Tile scenes; no global geometric packing is required.

## Fixtures versus representative content

- **Fixture:** labeled non-shipping data used to exercise infrastructure before representative content exists. `T-058A` is the canonical combat fixture task.
- **Representative content:** actual pre-alpha content authored against completed systems in Phase 11.
- No identity-specific gameplay branch may reference either fixture or representative definition IDs.
- Earlier DTO/model round trips are not final persistence proof; Phase 12 owns real file persistence.

## Phase summary

| Phase | Tasks | Theme |
|---:|---|---|
| 0 | T-001 – T-007 | Project foundation: engine, build, tests, layers, determinism, clock, registry, tracing |
| 1 | T-008 – T-017 | World and Tile model: identity, geometry, collision, exits, Maps, movement, discovery |
| 2 | T-018 – T-026 | Entities, perception, Known State, inventory, equipment, Nodes, loot, Skills |
| 3 | T-027 – T-034 | Shared action layer: parity, lifecycle, control claims, movement, gathering, interaction, Engage |
| 4 | T-035 – T-044C | Presentation baseline: camera, rendering, depth, HUD, overlays, map, character UI |
| 5 | T-045 – T-062 | Turn-based combat: encounters, authority, deferred manual intent, initiative, resources, abilities, Reactions, UI |
| 6 | T-063 – T-071 | Rune content model: definitions, identities, ports, ownership, triggers, conditions, selectors, actions, exits |
| 7 | T-072 – T-092 | Weaves, Rune Sets, runtime, interruption, editing boundaries, manual takeover |
| 8 | T-093 – T-104 | Authoring UX: Gambit-style rules, graph view, palette, validation, loadouts, overlays |
| 9 | T-105 – T-107 | Transparency: player explanation, development trace, no-silent-failure checks |
| 10 | T-108 – T-114B | Seals: modules, graph generation, sockets, validation, identity, influence, population, transactional creation |
| 11 | T-115 – T-119 | Representative content: Overworld, enemies, Items, limited-use Runes, starter Weaves |
| 12 | T-120 – T-125A | Persistence, player save/load, metrics, long-running automation soak |
| 13 | T-126 – T-138 | Acceptance scenarios A-N and independent completion audit |

## Scope discipline

- Current catalogues are representative and extensible, never closed maxima.
- Preserve deferred decisions as replaceable policies or interfaces. Do not finalize classes, full Attribute/Skill catalogues, death penalties, fleeing, Seal lifecycle, final combat formulas, final capacity formulas, or final balance unless the specification explicitly does so.
- Manual and automated control must use the same legal capabilities and known information.
- Do not introduce Possession, real-time action combat, mandatory Roam, automation-only Seals, or persistent Rune decision memory.
- Do not add the automated concept-art workflow to this package.

## Full ordered list

### Phase 0 — Project foundation
- T-001 Engine selection and technical decision record
- T-002 Project scaffold, build, and run recipe
- T-003 Headless domain test harness
- T-004 Layer boundaries and dependency direction
- T-005 Deterministic randomness and seed service
- T-005A Authoritative simulation clock
- T-006 Content definition registry foundation
- T-007 Diagnostics and execution trace bus

### Phase 1 — World and Tile model
- T-008 Tile identity, name, and description
- T-009 Tile logical bounds and variable geometry
- T-010 Collision geometry independent of artwork
- T-011 Cardinal exits and exit legality
- T-012 Map/Area as a Tile graph
- T-013 Tile contents ownership
- T-014 Continuous intra-Tile movement
- T-015 Intra-Tile navigation to action range
- T-016 Tile transition and entry placement
- T-017 Discovered connectivity and known map state

### Phase 2 — Entities, Items, Nodes, Skills
- T-018 Entity foundation and open-ended statistics
- T-019 Hostility and relationship state
- T-019A Spatial line-of-sight query foundation
- T-020 Perception, visibility, and concealment state
- T-020A Perception refresh and atomic Known State commit
- T-021 Known State boundary and query API
- T-022 Inventory and stackable resources
- T-023 Equipment and equipment prerequisites
- T-024 Resource Nodes, availability, and respawn
- T-025 Containers, loot, and enemy drops
- T-026 Skills and use-based progression

### Phase 3 — Shared action layer
- T-027 Action request, result, and routing model
- T-027A Action execution lifecycle and outcome semantics
- T-027B Action control claims and stop coordination
- T-028 Action registry and capability declaration
- T-029 Movement actions: navigation and cardinal transition
- T-030 Gather action
- T-031 Open and Loot actions
- T-032 Item use and equip actions
- T-032A Engage action and combat-initiation intent
- T-033 Manual input routed through the action layer
- T-034 Action failure reasons and messaging

### Phase 4 — Presentation baseline
- T-035 Fixed orthographic camera, follow, zoom, and small-Tile framing
- T-036 Layered environment rendering and free prop placement
- T-037 Y-axis depth sorting
- T-038 Foreground occlusion handling
- T-039 Eight-directional continuous movement presentation
- T-040 Lighting and particle support subset
- T-041 Main HUD: character status and Tile identity
- T-042 Exit readability and Tile bounds overlay
- T-043 Interaction feedback and floating failure messages
- T-044 Tile graph map screen
- T-044A Inventory and equipment UI
- T-044B Character and Skill UI
- T-044C Noncombat target selection, inspection, and Engage control

### Phase 5 — Turn-based combat
- T-045 Encounter model: combat as Tile state
- T-046 Combat triggers and participant activation
- T-047 Fixed initiative order and late involvement
- T-047A Combat turn and Reaction authority
- T-047B Deferred manual combat command intent
- T-048 Hidden participants in initiative
- T-049 Action Points and Movement Allowance
- T-050 Split movement and in-turn re-evaluation
- T-051 End Turn and stall prevention
- T-052 Exit locking and noncombat action suspension
- T-053 Occupancy and entity blocking
- T-054 Facing
- T-055 Line of sight
- T-056 Target shape model
- T-057 Ability model, costs, and preflight
- T-057A Generic ability effect model
- T-058 Representative ability content
- T-058A Combat test-fixture content
- T-059 Reactions as first-class combat opportunities
- T-059A Reaction control default and opportunity routing
- T-060 Combat conclusion and placeholder defeat
- T-060A Non-player combat turn driver
- T-061 Combat UI
- T-061A Combat movement and facing preview
- T-061B Combat action, target, LOS, and Reaction UI
- T-062 Manual combat turn end-to-end

### Phase 6 — Rune content model
- T-063 Rune definition model and categories
- T-063A Authored-object identity primitives
- T-064 Typed ports and value model
- T-065 Rune registry and extensibility
- T-066 Rune ownership, unlock sources, and charges
- T-066A Rune collection and charge UI
- T-067 Trigger and detected-state Runes
- T-068 Condition, operator, and value Runes
- T-069 Selector Runes over Known State
- T-070 Action Runes and ability-granted Runes
- T-071 Call, flow, and exit Runes

### Phase 7 — Weaves, Rune Sets, runtime
- T-072 Canonical Weave and transient activation representation
- T-072A Stable identity resolution and reference integrity
- T-073 Weave roles and entry points
- T-074 Reflex priority model
- T-075 Routine calls, result routes, and acyclic call validation
- T-076 Rune Set model
- T-077 Automation capacity model
- T-078 Structural validation and warnings
- T-079 Automation Runtime lifecycle
- T-080 Exploration evaluation model
- T-081 Rule evaluation and priority selection
- T-081A Decision-cycle fallthrough and soft-result suppression
- T-082 Target context and target loss
- T-083 Action and Routine result branching
- T-084 Weave exit runtime behavior
- T-085 Reflex interruption and single action owner
- T-086 Route-based Movement Focus
- T-087 Movement Stop hard-failure state
- T-088 Actionless-loop and runaway protection
- T-089 Combat automation turn driver
- T-089A Rune Set Reaction control integration
- T-090 Automated Reaction selection
- T-091 Combat automation snapshot and post-combat queue
- T-091A Live configuration edit application
- T-092 Manual takeover and nonconflicting manual input

### Phase 8 — Authoring UX
- T-093 Simple ordered rule builder
- T-093A Simple rule list interaction and lifecycle
- T-094 Rule and canonical model round trip
- T-095 Progressive disclosure of advanced rule features
- T-096 Rune palette with availability reasons
- T-097 Rune parameter editing
- T-098 In-game graph view
- T-098A Graph node and connection editing
- T-098B Graph and rule synchronization
- T-099 Typed connection enforcement in the graph editor
- T-100 Validation presentation in the editor
- T-101 Non-destructive editing and safe live application
- T-102 Rune Set loadout manager
- T-102A Gambit accessibility verification
- T-103 Automation status HUD and master Start/Stop control
- T-104 Known-state inspection overlay

### Phase 9 — Transparency and debugging
- T-105 Player-readable decision explanation
- T-106 Development trace panel
- T-107 Trace filtering and no-silent-failure enforcement

### Phase 10 — Seals
- T-108 Tile module content model
- T-109 Seal Tile-graph assembly
- T-109A Socket binding and Tile entry anchors
- T-109B Generated Map validation and deterministic graph tests
- T-110 Seed and reproducible generation identity
- T-111 Resource influence model
- T-112 Entrance Tile and return portal
- T-113 Seal population and respawn
- T-114 Seal creation interface
- T-114A Seal influence preview UI
- T-114B Seal creation commit, entry, and rollback

### Phase 11 — Representative content
- T-115 Authored Overworld content
- T-116 Enemy content set
- T-117 Item, resource, and container content
- T-118 Limited-use Rune content
- T-119 Starter Weaves and Rune Sets

### Phase 12 — Persistence and metrics
- T-120 Save schema and versioning
- T-121 Persist character, inventory, equipment, and Skills
- T-122 Persist Runes, Weaves, and Rune Sets
- T-123 Persist world discovery and Seal state
- T-124 Safe load state and out-of-combat save boundary
- T-124A Player save/load flow
- T-125 Session metrics
- T-125A Long-run automation soak

### Phase 13 — Acceptance scenarios
- T-126 Scenario A: fully manual RPG play
- T-127 Scenario B: manual movement with automated Reflexes
- T-128 Scenario C: full automated route
- T-129 Scenario D: manual takeover and fresh restart
- T-130 Scenario E: Movement Stop
- T-131 Scenario F: observable soft task failure
- T-132 Scenario G: tactical automated combat
- T-133 Scenario H: hidden combatant initiative
- T-134 Scenario I: Rune validation
- T-135 Scenario J: limited-use Rune
- T-136 Scenario K: Seal creation, graph assembly, and influence
- T-137 Scenario L: out-of-combat save and reload
- T-137A Scenario M: Reaction ownership and defaults
- T-137B Scenario N: combat snapshot and live-edit boundaries
- T-138 Pre-alpha completion audit

## Package validation

Before distribution or a full agentic run, validate at minimum:

- unique task IDs and filenames;
- all dependencies resolve and point backward in natural order;
- every task contains Goal, Scope, Acceptance criteria, and Verification; implementation tasks also contain Out of scope and Invariants, while acceptance-scenario tasks use a Pass condition;
- all `PA-*` requirements in the baseline specification are covered and no nonexistent IDs are cited;
- all `RM-ARC-*` contracts are cited by implementation tasks and verified by `T-138`;
- every task appears exactly once in this README;
- no concept-art workflow files or requirements are included;
- no old contradictory phrases remain for out-of-turn rejection, post-Commit `Interrupted` results, silent soft-failure filtering, combat saves, or global Tile packing.

See `REMEDIATION-REPORT.md` for the applied corrections and final validation results.
