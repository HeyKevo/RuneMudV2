# Rune MUD Pre-Alpha — Ordered Task Breakdown

This directory decomposes `docs/Rune_MUD_Pre-Alpha_Specification.md` into 138 micro tasks
intended to be completed **in numeric order**. Each task is a single session-sized unit of work.

## How to use these

- Work strictly in `T-001` to `T-138` order unless a task's **Depends on** line shows an
  earlier task is genuinely unrelated and can be parallelized.
- Start each task with `/implement-spec-task T-0NN` and read the `PA-*` requirements it cites
  in the specification before editing anything.
- Run `/spec-compliance-review` at the end of each phase, and at minimum after Phases 5, 7, and 13.
- A task is done when every box in its **Acceptance criteria** is checked and its **Verification**
  step was actually run, with real results recorded.

## Ordering rationale

The order is dependency-driven, not feature-driven. Three things are deliberately built early
because retrofitting them is expensive:

1. **T-007 trace bus** — before any behavior exists, so nothing is ever added without observability.
2. **T-021 Known State boundary** — before any Rune code, so automation can never have seen world state.
3. **T-027 shared action model** — before manual input or automation, so parity is structural rather than
   a property both paths have to remember to maintain.

Presentation (Phase 4) sits before combat because combat is unverifiable without a readable view.
Content (Phase 11) sits late because it should be authored against finished systems, not drive them.

## Phases

| Phase | Tasks | Theme |
|---|---|---|
| 0 | T-001 – T-007 | Project foundation: engine, build, tests, layers, determinism, registry, tracing |
| 1 | T-008 – T-017 | World and Tile model: identity, geometry, collision, exits, Maps, movement, discovery |
| 2 | T-018 – T-026 | Entities, perception, Known State, inventory, equipment, Nodes, loot, Skills |
| 3 | T-027 – T-034 | Shared action layer: the manual/automation parity spine |
| 4 | T-035 – T-044 | Presentation baseline: camera, rendering, depth, HUD, overlays, map |
| 5 | T-045 – T-062 | Turn-based combat: encounters, initiative, resources, geometry, abilities, reactions, UI |
| 6 | T-063 – T-071 | Rune content model: definitions, types, ownership, triggers, conditions, selectors, actions, exits |
| 7 | T-072 – T-092 | Weaves, Rune Sets, and the Automation Runtime |
| 8 | T-093 – T-104 | Authoring UX: rule builder, graph view, palette, validation, loadouts, overlays |
| 9 | T-105 – T-107 | Transparency: player explanation, development trace, no silent failure |
| 10 | T-108 – T-114 | Seals: modules, generation, seeds, influence, entrance, population, creation UI |
| 11 | T-115 – T-119 | Representative content: Overworld, enemies, items, limited-use Runes, starter Weaves |
| 12 | T-120 – T-125 | Persistence and session metrics |
| 13 | T-126 – T-138 | Acceptance scenarios A–L and the completion audit |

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
- T-020 Perception, visibility, and concealment state
- T-021 Known State boundary and query API
- T-022 Inventory and stackable resources
- T-023 Equipment and equipment prerequisites
- T-024 Resource Nodes, availability, and respawn
- T-025 Containers, loot, and enemy drops
- T-026 Skills and use-based progression

### Phase 3 — Shared action layer
- T-027 Action request, validation, and result model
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

### Phase 5 — Turn-based combat
- T-045 Encounter model: combat as Tile state
- T-046 Combat triggers and participant activation
- T-047 Fixed initiative order and late involvement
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
- T-058 Representative ability content
- T-059 Reactions as first-class combat events
- T-060 Combat conclusion and placeholder defeat
- T-061 Combat UI
- T-062 Manual combat turn end-to-end

### Phase 6 — Rune content model
- T-063 Rune definition model and categories
- T-064 Typed ports and value model
- T-065 Rune registry and extensibility
- T-066 Rune ownership, unlock sources, and charges
- T-067 Trigger and detected-state Runes
- T-068 Condition, operator, and value Runes
- T-069 Selector Runes over Known State
- T-070 Action Runes and ability-granted Runes
- T-071 Flow and exit Runes

### Phase 7 — Weaves, Rune Sets, runtime
- T-072 Canonical Weave representation
- T-073 Weave roles and entry points
- T-074 Reflex priority model
- T-075 Routine calls and acyclic call-graph validation
- T-076 Rune Set model
- T-077 Automation capacity model
- T-078 Structural validation and warnings
- T-079 Automation Runtime lifecycle
- T-080 Exploration evaluation model
- T-081 Rule evaluation and priority selection
- T-082 Target context and target loss
- T-083 Action result propagation and branching
- T-084 Weave exits
- T-085 Reflex interruption and single action owner
- T-086 Movement Focus routes and route start return
- T-087 Movement Stop hard failure
- T-088 Actionless-loop and runaway protection
- T-089 Combat automation turn driver
- T-090 Automated Reaction selection
- T-091 Combat Weave snapshot and safe edit boundary
- T-092 Manual takeover and nonconflicting manual input

### Phase 8 — Authoring UX
- T-093 Simple ordered rule builder
- T-094 Rule and canonical model round trip
- T-095 Progressive disclosure of advanced rule features
- T-096 Rune palette with availability reasons
- T-097 Rune parameter editing
- T-098 In-game graph view
- T-099 Typed connection enforcement in the graph editor
- T-100 Validation presentation in the editor
- T-101 Non-destructive editing tools
- T-102 Rune Set loadout manager
- T-103 Automation status HUD and stop control
- T-104 Known-state inspection overlay

### Phase 9 — Transparency and debugging
- T-105 Player-readable decision explanation
- T-106 Development trace panel
- T-107 Trace filtering and no-silent-failure enforcement

### Phase 10 — Seals
- T-108 Tile module content model
- T-109 Seal generation assembly
- T-110 Seed and reproducible generation identity
- T-111 Resource influence model
- T-112 Entrance Tile and return portal
- T-113 Seal population and respawn
- T-114 Seal creation interface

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
- T-125 Session metrics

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
- T-138 Pre-alpha completion audit
