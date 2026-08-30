# Rune MUD Pre-Alpha — Ordered Task Breakdown

This directory decomposes `docs/Rune_MUD_Pre-Alpha_Specification.md` into 167 micro tasks
intended to be completed **in natural task order**. Each task is a single session-sized unit of work.

This package has been revised under `docs/Rune_MUD_Microtask_Remediation_Specification.md`. See
`REMEDIATION-REPORT.md` for what changed and why, and `ARCHITECTURE-CONTRACTS.md` for the normative
runtime contracts the revised tasks depend on.

## Task ordering

Execute tasks in natural task order. A suffixed task follows its base task and precedes the next numeric
task. For example, T-061, T-061A, and T-061B all execute before T-062.

All `Depends on` references use the complete suffixed ID where applicable. A task never depends on a later
task in natural order.

## How to use these

- Work strictly in natural task order unless a task's **Depends on** line shows an earlier task is genuinely
  unrelated and can be parallelized.
- Start each task with `/implement-spec-task T-0NN` and read the `PA-*` requirements it cites
  in the specification before editing anything.
- Read the `RM-ARC-*` contracts a task cites in its **Architecture contracts** field. Those contracts are
  normative for the pre-alpha; they are technical contracts, not product decisions, and each remains
  replaceable.
- Run `/spec-compliance-review` at the end of each phase, and at minimum after Phases 5, 7, and 13.
- A task is done when every box in its **Acceptance criteria** is checked and its **Verification**
  step was actually run, with real results recorded.

## Task format

Each task carries these fields:

```markdown
- **Phase:** 5 — Turn-based combat
- **Depends on:** T-061A, T-055, T-056, T-059
- **Architecture contracts:** RM-ARC-002, RM-ARC-003
- **Requirements:** PA-UI-015, PA-UI-016
```

The **Architecture contracts** field is optional and present only where a contract applies. Every
`RM-ARC-*` contract is cited by at least one implementation task and verified by T-138.

## Fixtures versus shipping content

These are different things and must not be confused:

- A **test fixture** exists only to exercise a system. It is labeled as a fixture in the registry, is
  excludable from shipping content, and is never referenced by a hard-coded gameplay branch. T-058A is the
  canonical example.
- **Representative shipping content** is real pre-alpha content that proves an extensible system. It is
  authored against finished systems in Phase 11.

A task that claims production-facing behavior **may not be marked complete through a fixture**. Where an
earlier phase needs data before Phase 11, use an explicitly labeled fixture — never quietly create
production content that Phase 11 later has to replace.

Likewise, no task before Phase 12 may claim final save-and-load verification. Earlier phases prove model
serialization or in-memory persistence DTO round trips; T-120 through T-124 own real persistence, and T-122
owns the final automation-configuration save/load proof.

## Ordering rationale

The order is dependency-driven, not feature-driven. Several things are deliberately built early
because retrofitting them is expensive:

1. **T-005A simulation clock** — before any timed system, so respawn, statuses, and metrics cannot drift
   apart or become untestable.
2. **T-007 trace bus** — before any behavior exists, so nothing is ever added without observability.
3. **T-020A atomic Known State commit** — before any Rune code, so automation can never decide against a
   half-published perception scan.
4. **T-021 Known State boundary** — before any Rune code, so automation can never have seen world state.
5. **T-027 and T-027A shared action model and lifecycle** — before manual input or automation, so parity is
   structural rather than a property both paths have to remember to maintain.
6. **T-047A turn authority** — before any combat action, so no caller can act out of turn.
7. **T-072A stable identity** — before Rune Sets, editing, and persistence, so a rename can never break a
   reference and a deletion can never dangle.

Presentation (Phase 4) sits before combat because combat is unverifiable without a readable view.
Content (Phase 11) sits late because it should be authored against finished systems, not drive them.

## Phases

| Phase | Tasks | Theme |
|---|---|---|
| 0 | T-001 – T-007 | Project foundation: engine, build, tests, layers, determinism, clock, registry, tracing |
| 1 | T-008 – T-017 | World and Tile model: identity, geometry, collision, exits, Maps, movement, discovery |
| 2 | T-018 – T-026 | Entities, perception, Known State, inventory, equipment, Nodes, loot, Skills |
| 3 | T-027 – T-034 | Shared action layer: the manual/automation parity spine |
| 4 | T-035 – T-044C | Presentation baseline: camera, rendering, depth, HUD, overlays, map, character UI |
| 5 | T-045 – T-062 | Turn-based combat: encounters, authority, initiative, resources, geometry, abilities, reactions, UI |
| 6 | T-063 – T-071 | Rune content model: definitions, types, ownership, triggers, conditions, selectors, actions, exits |
| 7 | T-072 – T-092 | Weaves, Rune Sets, and the Automation Runtime |
| 8 | T-093 – T-104 | Authoring UX: rule builder, graph view, palette, validation, loadouts, overlays |
| 9 | T-105 – T-107 | Transparency: player explanation, development trace, no silent failure |
| 10 | T-108 – T-114B | Seals: modules, generation, placement, validation, seeds, influence, entrance, population, creation |
| 11 | T-115 – T-119 | Representative content: Overworld, enemies, items, limited-use Runes, starter Weaves |
| 12 | T-120 – T-125A | Persistence, save/load flow, session metrics, and the automation soak |
| 13 | T-126 – T-138 | Acceptance scenarios A–N and the completion audit |

## Scope discipline

Every task inherits the standing rules in `CLAUDE.md` and `.claude/rules/`. Two apply constantly:

- Representative pre-alpha content proves extensibility. It never defines a maximum, a closed
  enum, or a final catalogue.
- Where the specification defers a product decision, build the smallest replaceable boundary.
  Do not invent final semantics for death, fleeing, Seal lifecycle, capacity formulas, classes,
  the Attribute catalogue, or combat formulas.

## Full ordered list

### Phase 0 — Project foundation
- T-001 Engine selection and technical decision record
- T-002 Project scaffold, build, and run recipe
- T-003 Headless domain test harness
- T-004 Layer boundaries and dependency direction
- T-005 Deterministic randomness and seed service
- T-005A Authoritative game clock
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
- T-027 Action request, validation, and result model
- T-027A Action execution lifecycle and control claims
- T-028 Action registry and capability declaration
- T-029 Movement actions: navigate and cardinal transition
- T-030 Gather action
- T-031 Open and Loot actions
- T-032 Item use and equip actions
- T-033 Manual input routed through the action layer
- T-034 Action failure reasons and messaging

### Phase 4 — Presentation baseline
- T-035 Fixed orthographic camera, follow, and zoom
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
- T-044C Noncombat target selection and inspection

### Phase 5 — Turn-based combat
- T-045 Encounter model: combat as Tile state
- T-046 Combat triggers and participant activation
- T-047 Fixed initiative order and late involvement
- T-047A Combat turn and Reaction authority
- T-048 Hidden participants in initiative
- T-049 Action Points and Movement Allowance
- T-050 Split movement and in-turn re-evaluation
- T-051 End Turn and stall prevention
- T-052 Exit locking and noncombat action suspension
- T-053 Occupancy and entity blocking
- T-054 Facing
- T-055 Line of sight
- T-056 Target shape model
- T-057 Ability model and costs
- T-057A Generic ability effect model
- T-058 Representative ability content
- T-058A Combat test-fixture content
- T-059 Reactions as first-class combat events
- T-060 Combat conclusion and placeholder defeat
- T-060A Non-player combat turn driver
- T-061 Combat UI
- T-061A Combat movement and facing preview
- T-061B Combat action, target, LOS, and Reaction UI
- T-062 Manual combat turn end-to-end

### Phase 6 — Rune content model
- T-063 Rune definition model and categories
- T-064 Typed ports and value model
- T-065 Rune registry and extensibility
- T-066 Rune ownership, unlock sources, and charges
- T-066A Rune collection and charge UI
- T-067 Trigger and detected-state Runes
- T-068 Condition, operator, and value Runes
- T-069 Selector Runes over Known State
- T-070 Action Runes and ability-granted Runes
- T-071 Flow and exit Runes

### Phase 7 — Weaves, Rune Sets, runtime
- T-072 Canonical Weave representation
- T-072A Stable identity and reference integrity
- T-073 Weave roles and entry points
- T-074 Reflex priority model
- T-075 Routine calls and acyclic call-graph validation
- T-076 Rune Set model
- T-077 Automation capacity model
- T-078 Structural validation and warnings
- T-079 Automation Runtime lifecycle
- T-080 Exploration evaluation model
- T-081 Rule evaluation and priority selection
- T-081A Decision-cycle fallthrough and soft-failure suppression
- T-082 Target context and target loss
- T-083 Action result propagation and branching
- T-084 Weave exits
- T-085 Reflex interruption and single action owner
- T-086 Movement Focus routes and route start return
- T-087 Movement Stop hard failure
- T-088 Actionless-loop and runaway protection
- T-089 Combat automation turn driver
- T-089A Reaction ownership policy
- T-090 Automated Reaction selection
- T-091 Combat Weave snapshot and safe edit boundary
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
- T-101 Non-destructive editing tools
- T-102 Rune Set loadout manager
- T-102A Gambit accessibility verification
- T-103 Automation status HUD and stop control
- T-104 Known-state inspection overlay

### Phase 9 — Transparency and debugging
- T-105 Player-readable decision explanation
- T-106 Development trace panel
- T-107 Trace filtering and no-silent-failure enforcement

### Phase 10 — Seals
- T-108 Tile module content model
- T-109 Seal generation assembly
- T-109A Module placement and socket compatibility
- T-109B Generated Map validation and deterministic topology tests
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
- T-124 Safe load state and combat save boundary
- T-124A Player save/load flow
- T-125 Session metrics
- T-125A Long-run automation soak

### Phase 13 — Acceptance scenarios
- T-126 Scenario A: fully manual RPG play
- T-127 Scenario B: manual movement with automated Reflexes
- T-128 Scenario C: full automated route
- T-129 Scenario D: manual takeover and restart
- T-130 Scenario E: Movement Stop
- T-131 Scenario F: soft task failure
- T-132 Scenario G: tactical automated combat
- T-133 Scenario H: hidden combatant initiative
- T-134 Scenario I: Rune validation
- T-135 Scenario J: limited-use Rune
- T-136 Scenario K: Seal creation and influence
- T-137 Scenario L: save and reload
- T-137A Scenario M: Reaction ownership
- T-137B Scenario N: combat edit, stop, and restart snapshot
- T-138 Pre-alpha completion audit
