# Rune MUD — Pre-Alpha Product and Gameplay Specification

**Document status:** Pre-alpha baseline  
**Purpose:** Define the customer-visible behavior required for the first complete, extensible Rune MUD build  
**Primary audience:** Agentic coding system, project manager, game designer, UI/UX designer, and QA  
**Source basis:** Current design decisions, the current `Game Summary`, and compatible material from the Obsidian vault  
**Implementation stance:** This document defines what the product must do. It does not prescribe schedules, task breakdowns, programming patterns, or a specific engine.

---

## 1. Authority and Interpretation

This specification is the authoritative source for the pre-alpha. When it conflicts with an older vault note, unfinished template, backlog entry, or prior generated specification, this document prevails.

The following earlier ideas are explicitly superseded and must not be implemented as current requirements:

- The Possession mechanic.
- Action or twitch combat.
- A rule that characters inside Seals can be controlled only through Rune Weaves.
- A mandatory Roam phase before normal play or Rune execution.
- A requirement to clear all Shroud before other automation may run.
- A closed system containing only four Focus Weaves and two Reflex Weaves.
- The old per-Rune millisecond polling examples as a required execution model.
- Any assumption that current lists of Attributes, Skills, Runes, Traits, Entity Types, Items, Biomes, or Weaves are complete.

The current vault contains many placeholders and incomplete ideas. Where a system is not fully designed, the pre-alpha must provide the minimum representative content required to prove that the system works and can grow. Exact tuning values may be chosen reasonably for pre-alpha testing and must remain easy to change.

In this document:

- **Must** means required for the pre-alpha.
- **Should** means strongly preferred unless a clearly better solution fulfills the same intent.
- **May** means permitted but not required.
- Examples illustrate intended behavior and are not closed content lists.

---

## 2. Product Definition

### 2.1 Vision

Rune MUD is a graphical, MUD-inspired role-playing game that combines:

1. **Active RPG play**, in which the player directly controls the character.
2. **Idle and assisted play**, in which player-authored Rune Weaves make decisions and issue actions.
3. **Incremental progression**, in which repeated combat, gathering, crafting, exploration, and other actions improve the character and unlock additional automation capability.

The defining idea is that anything the character can legally do manually should be capable of being invoked by Rune automation when the player has the necessary Rune, Skill, item, knowledge, and other prerequisites.

Manual play and automated play are not separate simulations. They control the same character, operate in the same world, invoke the same actions, and obey the same rules.

### 2.2 Core player fantasy

The player learns how the world works, performs actions directly, and then teaches Rune Weaves how to perform those actions under player-defined conditions. A beginner should be able to create simple behavior as easily as setting up a Final Fantasy XII-style Gambit. Advanced players should be able to combine simple rules into substantially deeper behavior.

Examples of intended rules include:

```text
Self: HP below 50% AND Mana above Heal cost -> Cast Heal
Hostiles: two or more adjacent -> Use Whirlwind
Hostiles: three valid targets in pattern -> Cast Forked Lightning
Node: Iron detected -> Mine nearest Iron Node
Hostile detected -> Call Standard Combat Routine
Otherwise -> Continue current Movement Focus
```

### 2.3 Core design principles

#### PA-CORE-001 — Shared action rules
Every action must have one set of gameplay rules regardless of whether it was selected manually or by a Rune Weave. Automation must not receive special movement, targeting, combat outcomes, information, or success privileges.

#### PA-CORE-002 — Manual play is always viable
The player must be able to explore, move, interact, gather, manage inventory, and complete combat manually without requiring a Rune Weave.

#### PA-CORE-003 — Automation is optional and modular
The player must be able to run no automation, selected automation, or a complete automated configuration. A Rune Set may intentionally omit automated movement so the player can move manually while Reflex and Routine behavior remains available.

#### PA-CORE-004 — Gambit-like accessibility
Common automation behavior must be expressible through short, ordered condition-to-action rules. Complexity must arise primarily from combining understandable rules, not from making every rule difficult to construct.

#### PA-CORE-005 — Deterministic decisions
Given the same known state, Rune Set, priorities, and available actions, the automation system must make the same decision. Random behavior may occur only when a rule, action, or game mechanic explicitly calls for randomness.

#### PA-CORE-006 — Extensible systems
Current content is representative, not exhaustive. The game must permit new Runes, Weaves, Skills, abilities, Items, Nodes, enemy types, Tile templates, Biomes, Traits, status effects, targeting patterns, and combat mechanics to be added without redesigning the foundational gameplay model.

#### PA-CORE-007 — Standalone client
The pre-alpha must run as a standalone game client. It must not be delivered only as an HTML5 or browser game. The implementation team may select the engine that best satisfies this specification.

---

## 3. Pre-Alpha Objective and Scope

### 3.1 Objective

The pre-alpha must prove a complete miniature version of Rune MUD rather than a collection of disconnected technical demonstrations.

A player must be able to:

1. Enter a small authored Overworld.
2. Move and interact manually across multiple Tiles.
3. Gather at least one resource manually.
4. Enter and complete turn-based combat manually.
5. Create, edit, save, and equip Rune Weaves entirely inside the game.
6. Create a named Rune Set.
7. Activate automation and observe the character move, detect, gather, enter combat, choose combat actions, recover, and continue according to the configured rules.
8. Stop automation, take manual control, and later start automation again from a fresh runtime state.
9. Create and enter at least one procedurally assembled Seal influenced by a player-provided resource.
10. Gain persistent inventory, Skill experience, and Rune progression.
11. Save, close, reload, and retain the meaningful pre-alpha state.

### 3.2 In scope

- High-detail 2D pixel-art presentation framework.
- Static authored Overworld Tiles.
- Procedurally assembled Seal Tiles.
- Continuous movement inside a Tile.
- Cardinal transitions between Tiles.
- Manual exploration and interaction.
- Gridless turn-based tactical combat inside the current Tile.
- Fixed initiative, Action Points, separate Movement Allowance, reactions, facing, collision, and line-of-sight support.
- Rune inventory and availability.
- Focus, Reflex, and Routine Weaves.
- Named Rune Sets.
- In-game simple rule authoring and graph authoring.
- Deterministic Rune execution, results, exits, validation, and debugging.
- Basic inventory, equipment, resource Nodes, gathering, loot, and use-based Skill progression.
- One small Seal creation and generation loop.
- Local persistence.
- Session-rate statistics such as experience and resources per hour.

### 3.3 Not required for the pre-alpha

The following are deliberately deferred unless they are trivial to support:

- A complete story or campaign.
- Online accounts, multiplayer, trading, guilds, or live shared worlds.
- Final mobile support or final platform parity.
- Party or group control.
- A complete crafting economy.
- Final death penalties, corpse recovery, or permanent loss.
- Final fleeing, surrender, reputation, crime, or faction systems.
- Final Attribute and Sub-Attribute catalogues.
- Final classes or character-building model.
- Final damage, armor, resistance, status, flanking, backstab, cover, or line-of-sight formulas.
- Final Seal persistence, collapse, repopulation, and endgame rules.
- Final Shroud/fog-of-war design.
- Final Rune capacity formula.
- Final art assets, animation counts, audio catalogue, or content volume.
- Seal Scroll marketplace or online sharing. The generation model should nevertheless be compatible with deterministic seed-based recreation.

---

## 4. Canonical Terminology

### 4.1 Player and character

- **Player:** The person using the game.
- **Character:** The in-game player-controlled Entity. The player directly controls this same Character in the Overworld and in Seals.
- **Entity:** A Character, enemy, NPC, creature, or other actor with gameplay state.

There is no Possession layer between the Player and Character.

### 4.2 World terms

- **Overworld:** The authored, persistent game world. It may contain towns, forests, caves, dungeons, buildings, NPCs, enemies, Nodes, services, and other conventional RPG content.
- **Area or Map:** A connected collection of Tiles. A town, forest, dungeon, cave system, and Seal are Maps or Areas rather than individual Tiles.
- **Seal:** A magical portal or binding that provides access to an independently generated magical realm. A Seal realm is a procedurally assembled Map made from Tiles and influenced by resources provided by the player.
- **Tile:** One discrete gameplay location equivalent to a room in a traditional MUD. A Tile may be a washroom, tavern room, jail cell, corridor, forest clearing, cave chamber, boss arena, or another location. It may vary freely in size and shape.
- **Exit:** A connection from the current Tile to another Tile. A Tile may have at most one North, one South, one East, and one West exit.

A Tile is not a 48×48 or 64×64 gameplay grid cell. Pixel-art construction units are an art-production concern and do not constrain Tile size, shape, movement, combat, or Rune logic.

### 4.3 Rune terms

- **Rune:** An atomic automation capability such as a trigger, condition, value, selector, operator, action, flow instruction, or Weave exit.
- **Rune Weave or Weave:** A player-authored automation program made from Runes.
- **Focus Weave:** An ongoing objective or normal activity, such as following a route, exploring, gathering, or traveling. Only one Focus owns normal automation at a time.
- **Reflex Weave:** A prioritized response to a detected event or current state, such as a hostile being detected, low health, a resource Node being detected, combat beginning, or inventory changing.
- **Routine Weave:** A reusable sequence called by a Focus or Reflex, such as standard combat, mining, healing, looting, or returning to a location.
- **Rune Set:** A named loadout containing the Weaves, priorities, starting Focus, enabled Reflexes, Rune parameters, and related automation configuration the player wants to use together.
- **Known State:** The information the Character legitimately knows through perception, discovery, inventory, status, and game rules. Rune automation may use only Known State.
- **Automation Runtime:** The currently running evaluation of the selected Rune Set.

---

## 5. Visual Presentation and Camera

### 5.1 Art direction

#### PA-VIS-001 — Overall style
The game must use a high-detail 2D pixel-art presentation with a fixed orthographic, high-angle, three-quarter top-down perspective.

#### PA-VIS-002 — Pixel treatment
The visual style must use crisp, deliberately pixelated edges and a modern HD pixel-art aesthetic. Placeholder art is acceptable in pre-alpha, but the rendering system must support the intended style.

#### PA-VIS-003 — Fixed orientation
The camera must be orthographic, must not use perspective scaling, and must not rotate.

#### PA-VIS-004 — Camera following and zoom
The camera must follow the Character inside the current Tile and allow player-controlled zoom within sensible limits. Automatic camera rotation is prohibited.

#### PA-VIS-005 — Vertical surfaces
The presentation must support visible building walls, cliff faces, cave walls, tree trunks, doors, bridges, and other vertical or raised-looking surfaces while retaining two-dimensional gameplay.

#### PA-VIS-006 — Layered environments
Tiles must support layered terrain combined with freely positioned environmental sprites and props rather than requiring all visible objects to conform to a gameplay grid.

#### PA-VIS-007 — Depth sorting
Characters and objects must use Y-axis depth sorting or equivalent visible behavior so a Character can correctly move behind and in front of trees, walls, furniture, props, and Entities.

#### PA-VIS-008 — Separate collision and artwork
Collision boundaries must be independent of sprite artwork. For example, a tree may block movement at its trunk without treating the full canopy as solid.

#### PA-VIS-009 — Foreground occlusion
Roofs, canopies, arches, cave overhangs, and similar foreground art must be capable of fading, hiding, cutting away, or otherwise preserving visibility of the Character and critical gameplay information.

#### PA-VIS-010 — Lighting support
The presentation must support modern 2D lighting concepts including ambient shading, directional or contact shadows, torches, spell lighting, particles, and later day/night variation. The pre-alpha may use a limited representative subset.

#### PA-VIS-011 — Consistent rendering rules
Towns, forests, caves, ruins, wilderness, dungeons, interiors, the Overworld, and Seals must use the same camera, scale philosophy, depth rules, and movement presentation.

#### PA-VIS-012 — Character movement presentation
The Character should support eight-directional movement with fluid continuous motion inside a Tile.

---

## 6. World, Maps, Tiles, and Exits

### 6.1 World organization

#### PA-WORLD-001 — Authored Overworld
The Overworld must be an actual authored game world rather than a menu or staging room. Even in pre-alpha, it must contain several connected Tiles and at least one recognizable functional location such as a settlement/workshop area, road, forest, or mine entrance.

#### PA-WORLD-002 — Shared Tile model
The Overworld and Seals must use the same Tile, Entity, movement, interaction, combat, perception, and Rune rules unless a specific modifier says otherwise.

#### PA-WORLD-003 — Maps contain Tiles
Maps and Areas contain Tiles. Enemies, Nodes, Items, hazards, and interactables belong to a Tile rather than directly to the Map.

### 6.2 Tile behavior

#### PA-TILE-001 — MUD-room definition
A Tile must be treated as one discrete room/context. It may vary from a very small interior to a very large arena and may be rectangular, L-shaped, organic, narrow, wide, or otherwise irregular.

#### PA-TILE-002 — Continuous intra-Tile movement
The Character must move freely and continuously inside a Tile. Exploration movement must not be restricted to an underlying art grid.

#### PA-TILE-003 — Multiple contents
A Tile may contain multiple enemies, NPCs, Nodes, chests, loose Items, obstacles, hazards, doors, stairs, props, and other interactables simultaneously.

#### PA-TILE-004 — Cardinal exits
A Tile may expose zero to four normal inter-Tile exits, with no more than one exit on each side: North, South, East, and West.

#### PA-TILE-005 — Exit semantics
Crossing or using an exit must leave the current Tile and place the Character at the corresponding entry point in the connected Tile. The exact visual transition may vary by exit type, but the player must understand that the current Tile changed.

#### PA-TILE-006 — Tile-local reasoning
Rune conditions such as detected hostiles, detected Nodes, nearby Items, and available exits must ordinarily refer to the current Tile unless the Rune explicitly describes a broader scope.

#### PA-TILE-007 — Intra-Tile navigation
When automation selects a target inside the current Tile, it must be able to navigate the Character into the legal range needed to perform the selected action without requiring the player to author pixel coordinates or individual footsteps.

#### PA-TILE-008 — Collision
The Character and other Entities must respect the Tile's collision geometry. Solid obstacles and Entities must affect legal movement.

#### PA-TILE-009 — Tile boundary inspection
The player must have an optional information overlay that can display the current Tile's logical bounds and its exits without permanently covering or degrading the artwork.

#### PA-TILE-010 — Exit readability
Normal play must provide a readable way to identify available cardinal exits through environment composition, HUD indicators, a map, an optional overlay, or a combination of those methods.

#### PA-TILE-011 — Tile identity
Every Tile must have a stable identity and player-readable name. A Tile may also provide a concise location description, preserving the MUD-room concept without making the game text-based.

### 6.3 Map display

#### PA-MAP-001 — Tile graph map
The player must be able to view a map showing discovered Tiles and the known North/South/East/West connections between them.

#### PA-MAP-002 — Current location
The map must clearly identify the Character's current Tile.

#### PA-MAP-003 — Discovery-safe information
The map and automation UI must not reveal hidden Tiles, concealed actors, or other information the Character has not legitimately discovered.

---

## 7. Seal Creation and Procedural Realms

### 7.1 Fiction and purpose

#### PA-SEAL-001 — Magical realm presentation
Seals must be presented as magical portals or bindings leading to independent realms such as forests, caves, ruins, or other fantasy environments. They must not be presented as science-fiction simulations or virtual spaces.

#### PA-SEAL-002 — Procedural Map
A Seal must create or open a procedurally assembled Map composed of multiple Tiles.

#### PA-SEAL-003 — Handcrafted Tile modules
Seal Maps must be assembled from handcrafted, variable-size Tile modules connected through compatible cardinal exits and placement rules. The generated result must be traversable and visually coherent.

#### PA-SEAL-004 — Variable module examples
The generation model must support, at minimum, small rooms, long corridors, irregular rooms, and large encounter spaces without treating any of them as multiple gameplay Tiles solely because of physical size.

#### PA-SEAL-005 — Resource influence
The Seal creation interface must allow the player to provide at least one resource that influences the generated realm. For the pre-alpha, Wood may bias generation toward forest-themed Tiles and/or forest-related content.

#### PA-SEAL-006 — Influence is communicated
Before creation, the player must be shown the intended direction of each provided resource's influence. The interface need not promise an exact layout or exact counts.

#### PA-SEAL-007 — Seed compatibility
A generated Seal must have a seed or equivalent reproducible identity. The same relevant generation inputs and identity should recreate the same pre-alpha Map. The player need not receive a full sharing marketplace in pre-alpha.

#### PA-SEAL-008 — Entrance and return
The Seal must contain an Entrance Tile with a portal or equivalent return point to the Overworld. The Character may return through it while not in combat.

#### PA-SEAL-009 — No mandatory automation phase
Entering a Seal must not force Roam, Shroud clearing, or any other automated phase. The player may begin manually, start automation immediately, or use any valid Rune Set.

#### PA-SEAL-010 — Repeatable content support
Entities and Nodes must be capable of having configurable respawn or replenishment behavior. The pre-alpha must demonstrate at least one repeatable enemy or resource source so a Rune route can continue to find changing current-state content. Exact reset rules are provisional.

---

## 8. Character Control and Exploration

### 8.1 Manual control

#### PA-CTRL-001 — Manual control everywhere
The player must be able to control the same Character manually in the Overworld and in Seals.

#### PA-CTRL-002 — Manual exploration actions
Outside combat, manual control must support movement, cardinal Tile transitions, interaction with nearby objects, gathering, opening/looting, inventory use, and initiating combat where legal.

#### PA-CTRL-003 — Shared action availability
If an action is legal for automation, the player must be able to invoke the same underlying action manually, subject to the same prerequisites. If an action is illegal manually, automation must not bypass that restriction.

### 8.2 Automation state

#### PA-CTRL-004 — Master automation control
The player must have an always-accessible control to start and stop the Automation Runtime.

#### PA-CTRL-005 — Full manual mode
Stopping automation must stop all automatic evaluation and action immediately at a safe boundary, discard the current runtime position, and leave the player in full manual control.

#### PA-CTRL-006 — Fresh automation restart
Starting automation must create a fresh runtime, load the selected Rune Set, inspect current Known State, and begin from each relevant Weave's entry behavior. It must not resume a previous instruction pointer or hidden call stack.

#### PA-CTRL-007 — Assisted configurations
A Rune Set may leave Movement without an active Focus while keeping Reflexes and callable Routines enabled. This allows the player to move manually while automation responds to conditions such as detected resources, combat, or recovery.

#### PA-CTRL-008 — Conflicting manual takeover
A manual command must always be accepted. If the command conflicts with an action or movement currently owned by automation, the pre-alpha must treat it as a full manual takeover: stop the Automation Runtime and perform the manual command. The player may restart automation afterward.

#### PA-CTRL-009 — Nonconflicting manual input
Manual control of a capability intentionally left unautomated by the selected Rune Set must not by itself disable unrelated enabled Reflexes or Routines.

### 8.3 Character knowledge

#### PA-KNOW-001 — Known State only
Rune automation must reason only from information available to the Character. It must not inspect hidden world state merely because the game engine contains it.

#### PA-KNOW-002 — Perception before automation targeting
A concealed, invisible, hidden, or otherwise unknown target must not be available to Rune selectors until game rules make it known to the Character.

#### PA-KNOW-003 — Detection produces usable context
Detection behavior must be capable of producing a typed current-state result such as Hostile Detected, Iron Node Detected, Item Detected, or Chest Detected. Actions requiring a target must consume an appropriate detected/selected target context.

#### PA-KNOW-004 — No automation memory requirement
The Rune Runtime must not require persistent memories such as "this Tile used to contain Iron" or "I killed five enemies earlier." Decisions should use current state such as current inventory quantity, current Tile contents, current health, current equipment, and current statuses.

#### PA-KNOW-005 — Analytics are separate
Historical totals and rates may be tracked for player feedback, including Iron per hour, experience per hour, enemies defeated per hour, or similar statistics. These metrics do not become Rune decision memory unless a future design explicitly introduces that capability.

---

## 9. Turn-Based Tactical Combat

### 9.1 Combat context

#### PA-COMBAT-001 — Combat uses the current Tile
Combat must occur directly inside the current Tile using its existing geometry, obstacles, hazards, Entities, and visual presentation. Combat must not transition to a separate abstract battlefield.

#### PA-COMBAT-002 — Gridless tactical movement
Combat movement must remain continuous and gridless within the Tile. The system may calculate paths and distances internally, but the player must not be restricted to chessboard squares.

#### PA-COMBAT-003 — Combat triggers
Combat may begin when the player attacks, an Offensive Reflex elects to engage a known target, a hostile Entity initiates, a concealed enemy attacks, or another explicit game event begins hostilities.

#### PA-COMBAT-004 — Tile-wide participant activation
When combat begins, all hostile enemies and player-controlled combatants currently present in the Tile must be activated into the encounter. Hidden, invisible, or stealthed enemies are included internally even when they are not yet known to the player.

#### PA-COMBAT-005 — Other entities can join from within the Tile
An Entity already in the Tile that was not initially hostile may be drawn into the encounter later. It must use its already established initiative position rather than receiving a new arbitrary place in the order.

#### PA-COMBAT-006 — No inter-Tile reinforcement
No Entity may enter the current Tile from another Tile while combat is active.

#### PA-COMBAT-007 — Tile exits locked during ordinary combat movement
Combatants may move freely within the Tile but may not cross a normal Tile exit while combat remains active. A future explicit flee action may override this rule, but fleeing is not required for pre-alpha.

#### PA-COMBAT-008 — Noncombat actions suspend
Normal gathering, route movement, and other exploration actions must suspend or cancel appropriately when combat begins.

### 9.2 Initiative and rounds

#### PA-COMBAT-009 — Fixed initiative order
Combat must use a fixed initiative order. Initiative is established for every relevant Entity in the Tile and does not reroll at the start of each round.

#### PA-COMBAT-010 — Initiative exists before later involvement
Every Entity that may join combat from within the Tile must already have an initiative value or relative order available. Joining later inserts the Entity at that existing position.

#### PA-COMBAT-011 — Hidden initiative does not reveal hidden actors
The internal initiative order may include concealed actors, but the player-facing initiative display must not reveal information the Character does not know. Hidden entries may be omitted or concealed until discovery.

#### PA-COMBAT-012 — Cyclic turn order
After the final active combatant acts, initiative returns to the first eligible combatant and continues until combat ends.

### 9.3 Turn resources

#### PA-COMBAT-013 — Separate Movement Allowance and AP
Each combatant must receive a Movement Allowance and a separate pool of Action Points for its turn.

#### PA-COMBAT-014 — Split movement
A combatant may divide its available movement before, between, and after actions as many times as desired, provided total movement does not exceed the remaining allowance and each path is legal.

#### PA-COMBAT-015 — Action costs
Combat actions, Skills, Spells, Items, and other abilities must declare their AP and other resource requirements. Exact costs are pre-alpha tuning values.

#### PA-COMBAT-016 — Re-evaluation during a turn
After movement or an action resolves, the acting combatant may continue while it has legal movement, AP, reactions, or other permitted choices remaining.

#### PA-COMBAT-017 — End Turn
The player and automation must both have a legal End Turn action. If automation cannot produce any further legal action, it must end the turn rather than stall indefinitely.

### 9.4 Spatial rules

#### PA-COMBAT-018 — Entity blocking
Combatants occupy physical space and block movement through their occupied footprint unless a specific ability permits movement through, over, or around them.

#### PA-COMBAT-019 — Facing
Combatants must have a facing direction that is tracked independently of their identity and position. Movement and actions may change facing.

#### PA-COMBAT-020 — Positional extensibility
The combat system must support future mechanics based on front, side, rear, flanking, backstab, adjacency, distance, surrounding, formations, zones, or similar spatial relationships. Exact bonuses are not required for pre-alpha.

#### PA-COMBAT-021 — Line of sight
Relevant ranged attacks, Spells, detection, and targeting must require line of sight. The exact final line-of-sight rules are deferred, but the pre-alpha must demonstrate obstruction by at least one solid object.

#### PA-COMBAT-022 — Target shapes
The combat system must support abilities that target at least:

- A single target.
- The acting Character or self.
- A radius around the caster.
- Multiple targets in a defined chain, fork, line, cone, or other spatial pattern.

The pre-alpha may implement a representative subset sufficient for Whirlwind and Forked Lightning.

### 9.5 Reactions

#### PA-COMBAT-023 — Reactions outside the normal turn
Combat must support Reactions triggered outside a combatant's normal turn.

#### PA-COMBAT-024 — Reaction eligibility
A Reaction must define its trigger, legal target, resource or availability limit, and result. A Reaction must not execute when its requirements are not met.

#### PA-COMBAT-025 — Manual and automated Reactions
The player may select a Reaction manually when prompted, or a Reflex Weave may select it automatically according to priority and current Known State.

### 9.6 Manual and automated combat parity

#### PA-COMBAT-026 — Same legal choices
Combat automation must choose from the same movement destinations, actions, targets, Skills, Spells, Items, and Reactions available to the manual player.

#### PA-COMBAT-027 — Turn-driven Combat Routine
When automation controls the Character's turn, the active combat behavior must evaluate at the start of the turn and after each resolved movement or action until it ends the turn or exhausts legal options.

#### PA-COMBAT-028 — Dynamic selectors
Automated combat must select targets by current criteria rather than a permanent Entity identifier. Supported examples include nearest hostile, lowest-health known hostile, adjacent hostile count, known hostiles in an ability pattern, and nearest legal target.

#### PA-COMBAT-029 — Spatial decision examples
The pre-alpha automation must be capable of expressing and executing at least these tactical decisions:

```text
If two or more known hostiles are adjacent -> Use Whirlwind
If three or more known hostiles fit Forked Lightning's pattern -> Cast Forked Lightning
If a known hostile is out of basic-attack range -> Move toward a legal attack position
If a known hostile is in basic-attack range -> Attack
If no useful action remains -> End Turn
```

#### PA-COMBAT-030 — Combat conclusion
For pre-alpha, combat must end when no living hostile participant remains. The system must then return to exploration and re-evaluate the currently selected automation configuration from a clean decision boundary.

#### PA-COMBAT-031 — Placeholder defeat behavior
Reaching zero health must produce a clear defeat state, stop automation, and return the player to a safe playable state without permanent loss. Exact death penalties and recovery rules are deferred and must not be embedded into unrelated systems.

---

## 10. Rune System

### 10.1 Rune purpose and categories

#### PA-RUNE-001 — Atomic capabilities
A Rune must represent one understandable capability. Rune categories must be able to include:

- Triggers and detected states.
- Conditions.
- Values.
- Operators.
- Dynamic selectors.
- Actions.
- Flow and Routine calls.
- Weave exits.

#### PA-RUNE-002 — No closed catalogue
The Rune catalogue must not be limited to the current vault folders or pre-alpha examples.

#### PA-RUNE-003 — Actions as Runes
Character actions, Skills, Spells, and special abilities intended for automation may be represented by Action Runes. Whirlwind and Forked Lightning are valid examples.

#### PA-RUNE-004 — Rune availability sources
The system must support Runes that are:

- Universal and available to everyone.
- Granted by a Skill, class, trainer, or other Character progression.
- Granted by learning a Spell or ability.
- Found as Items.
- Awarded by quests or discoveries.
- Created through crafting or inscription.

The pre-alpha need not demonstrate every source, but the model must not assume only one acquisition method.

#### PA-RUNE-005 — Unlimited and limited-use Runes
The system must support both indefinitely reusable Runes and Runes with a limited owned quantity or charge count.

#### PA-RUNE-006 — Limited-use consumption
A limited-use Rune must display its remaining uses. A use must be consumed only when the associated action is committed successfully enough to count as an execution. Failed prerequisites and invalid targets must not silently consume a use.

#### PA-RUNE-007 — Saved reference after depletion
A Weave containing a limited-use Rune must remain saved when the player has zero uses remaining. The Rune must be marked unavailable at runtime and become usable again when the player obtains additional uses.

### 10.2 Automation capacity

#### PA-RUNE-008 — Capacity support
The active Rune Set must be subject to a visible automation capacity, maximum, or comparable constraint. The precise formula is not final.

#### PA-RUNE-009 — Configurable capacity model
For pre-alpha, a simple configurable capacity-point or active-Rune limit may be used. The player must see current usage and the limit, and the game must prevent activation of a Rune Set that exceeds it.

#### PA-RUNE-010 — Capacity is not a closed design
The chosen pre-alpha capacity numbers and formula must be treated as tuning placeholders rather than permanent progression rules.

---

## 11. Weave Types and Rune Sets

### 11.1 Freely created Weaves

#### PA-WEAVE-001 — Player-created Weaves
The player must be able to create, name, edit, duplicate, save, enable, disable, and delete Weaves inside the game.

#### PA-WEAVE-002 — Three Weave categories
Every Weave must be assigned one of three roles:

- Focus.
- Reflex.
- Routine.

#### PA-WEAVE-003 — Unlimited saved designs
The player may save multiple Weaves of each category. Active capacity may be limited, but the catalogue of saved designs must not be restricted to one hard-coded Weave of each type.

### 11.2 Focus Weaves

#### PA-WEAVE-004 — One current Focus
Only one Focus Weave may own normal automated activity at a time.

#### PA-WEAVE-005 — Focus examples
A Focus may represent a route, exploration behavior, travel objective, gathering objective, patrol, or another ongoing goal.

#### PA-WEAVE-006 — Focus starts at entry
When selected or switched to, a Focus begins at its defined entry point and evaluates from the beginning.

### 11.3 Reflex Weaves

#### PA-WEAVE-007 — Reflex eligibility
Enabled Reflex Weaves remain eligible while automation is active and evaluate when their relevant event occurs or relevant current state changes.

#### PA-WEAVE-008 — Reflex priority
Reflexes must have explicit deterministic priority levels. When multiple Reflexes are eligible, the highest-priority eligible Reflex acts first.

#### PA-WEAVE-009 — One action-producing Reflex
Only one action-producing Reflex may control the Character at a time.

#### PA-WEAVE-010 — Higher-priority interruption
A higher-priority Reflex may interrupt a lower-priority Focus, Reflex, or Routine when its trigger requires immediate handling. The interrupted work returns an Interrupted result and is not resumed at its previous instruction.

### 11.4 Routine Weaves

#### PA-WEAVE-011 — Reusable behavior
A Routine must be callable from a Focus, Reflex, or another Routine.

#### PA-WEAVE-012 — Nested calls without recursion
Routines may call other Routines only when the call graph remains acyclic. Direct and indirect recursion must be rejected during validation.

#### PA-WEAVE-013 — Routine examples
Representative Routines include Standard Combat, Mine Target, Heal, Loot, and Return to Route Start.

### 11.5 Rune Sets

#### PA-SET-001 — Named loadouts
The player must be able to create and label multiple Rune Sets comparable to equipment loadouts.

#### PA-SET-002 — Rune Set contents
A Rune Set must preserve at least:

- Its name.
- Its designated starting Focus, if any.
- Enabled Reflex Weaves.
- Reflex priority order.
- References to required Routines.
- Rune parameters and thresholds.
- Movement route configuration.
- Capacity usage.

#### PA-SET-003 — Select before or during play
The player must be able to select the Rune Set that will run before starting automation. Changing the selected set while automation is active may stop and restart the runtime cleanly.

#### PA-SET-004 — Example loadouts
The system must support configurations such as:

- Fully manual: automation off.
- Manual Movement with automatic combat/recovery Reflexes.
- Safe Mining.
- Hostile Hunting.
- Seal Exploration.
- Full Automation.

These names are examples rather than required final presets.

---

## 12. Rune Execution Runtime

### 12.1 Entry and evaluation

#### PA-EXEC-001 — One entry point
Every Weave must have exactly one defined entry point.

#### PA-EXEC-002 — Deterministic order
Rules and branches within a Weave must evaluate in a deterministic, visible order.

#### PA-EXEC-003 — Exploration evaluation
Outside combat, evaluation should occur in response to meaningful events and current-state changes such as entering a Tile, detecting content, completing an action, changing health, changing inventory, or a Reflex finishing. The pre-alpha must not depend on the abandoned millisecond timing examples.

#### PA-EXEC-004 — Combat evaluation
During combat, automated decisions evaluate on the Character's turn and at valid decision points after movement or actions. Reactions evaluate when their trigger occurs.

#### PA-EXEC-005 — Reflex before Focus
At a normal decision point, eligible Reflexes evaluate in priority order before the current Focus continues.

### 12.2 Conditions and rules

#### PA-EXEC-006 — Pass/fail conditions
Every condition must resolve to Pass or Fail using current Known State.

#### PA-EXEC-007 — Failure continues
A failed condition must skip its dependent action or branch and continue to the next eligible rule. A condition failure must not halt the Weave by itself.

#### PA-EXEC-008 — Combined conditions
A rule must support understandable combinations such as:

```text
Health below 50% AND Mana greater than Heal cost -> Cast Heal
```

#### PA-EXEC-009 — Priority row behavior
The common rule model must permit an ordered list in which the first highest-priority rule with a valid, executable result is selected. After an action or called Routine resolves, current state is reevaluated.

### 12.3 Targeting and selectors

#### PA-EXEC-010 — Never a permanent specific Entity
A Rune rule must not depend on selecting a permanent runtime Entity ID such as "Goblin #18472." It must use a dynamic selector evaluated against current Known State.

#### PA-EXEC-011 — Selector examples
Selectors must be capable of representing at least:

- Nearest known hostile.
- Lowest-health known hostile.
- Known hostiles adjacent to the Character.
- Known hostiles fitting an ability's target pattern.
- Nearest known Node of a selected Type.
- Known Item or chest matching a category.

#### PA-EXEC-012 — Target-producing context
An Action Rune that requires a target must receive a valid target or target set from a trigger, detection result, or selector. A standalone "Attack Enemy" with no valid detected/selected enemy context must not be considered executable.

#### PA-EXEC-013 — Target loss
If a target becomes invalid after selection but before completion, the action must return an appropriate failure result, display the reason, and continue according to the Weave's flow.

### 12.4 Action results

#### PA-EXEC-014 — Standard result set
Actions and called Weaves must be capable of returning at least:

- Success.
- Failed.
- Unavailable.
- Interrupted.
- Cancelled.

A specific reason must accompany the result where useful, such as No Pickaxe, Insufficient Mana, Target Lost, or Player Override.

#### PA-EXEC-015 — Results are branchable
Advanced Weaves must be able to branch or choose an exit based on an action or Routine result. Simple rules do not need to expose this complexity unless the player expands them.

#### PA-EXEC-016 — Ordinary failures continue
An ordinary action failure must display a concise message, write a trace entry, return its result, and continue to the next appropriate rule or exit.

Example:

```text
Mine Iron -> Failed: No Pickaxe -> display "No Pickaxe" -> continue
```

#### PA-EXEC-017 — Unavailable ability continues
An unavailable combat or Skill action, such as insufficient Mana, must not freeze the runtime. It must return Unavailable and permit lower-priority alternatives to be considered.

### 12.5 Weave exits

#### PA-EXEC-018 — Required exits
Weaves must support these pre-alpha exit behaviors:

- **Return:** Return control to the caller or previously interrupted activity, then reevaluate that activity from its entry/current logical state rather than resuming an instruction pointer.
- **Complete:** Mark the current Weave objective complete. If it is a Focus and no Switch occurs, automation remains active but idle/monitoring and alerts the player that no Focus is running.
- **Switch Focus:** Select another named Focus and begin it at its entry point.
- **Stop:** Stop the entire Automation Runtime and alert the player.

#### PA-EXEC-019 — No instruction-pointer resume
Return must never mean "continue at Rune 17 where execution was interrupted." It means that the receiving Weave begins a fresh evaluation using current state.

#### PA-EXEC-020 — Explicit exit visibility
The player must be able to see and configure a Weave's relevant exit behavior in the editor.

### 12.6 Movement failure

#### PA-EXEC-021 — Movement Stop is a hard failure
When an active Movement behavior cannot perform a required route transition or cannot reach its required route start, it must enter Movement Stop, stop the entire Automation Runtime, and alert the player with the reason.

Examples include:

- A requested North exit does not exist.
- The route start is unreachable through known legal connections.
- A required movement target cannot be reached.

#### PA-EXEC-022 — Nonmovement failure remains soft
Missing tools, insufficient resources, depleted Nodes, unavailable Skills, and similar ordinary task failures must not automatically stop the entire Automation Runtime unless a future explicit rule tells it to do so.

### 12.7 Automation stop and restart

#### PA-EXEC-023 — Runtime state is discarded on stop
Stopping automation must discard active Focus progress, Routine call position, Reflex execution position, and other transient runtime state.

#### PA-EXEC-024 — Restart reevaluates everything
Starting automation again must reload the selected Rune Set and reevaluate current Known State from the beginning.

#### PA-EXEC-025 — Route restart behavior
For pre-alpha, a route-based Movement Focus must define a route start. When automation starts away from that start, it must attempt to travel back to the start using known legal Tile connections and then begin the route from its first step.

#### PA-EXEC-026 — Route restart failure
If the route start cannot be reached, Movement Stop applies.

### 12.8 Loop protection

#### PA-EXEC-027 — No arbitrary recursion
A Weave may not directly or indirectly call itself. The editor must reject recursive call chains.

#### PA-EXEC-028 — Explicit repetition only
Future repetition must use explicit bounded or state-controlled constructs such as Repeat, Repeat Until, or For Each rather than recursive calls. The pre-alpha may use route looping and normal repeated reevaluation without exposing a general loop Rune.

#### PA-EXEC-029 — Actionless-loop protection
The runtime must detect repeated evaluation that produces no action, state change, wait, exit, or valid progression. It must yield safely, report the problem in the debug trace, and avoid freezing or consuming uncontrolled processing time.

---

## 13. Validation and Editing

### 13.1 Validation boundaries

#### PA-VALID-001 — Validate only knowable structure and ownership
Authoring-time validation must use facts available from the player's Rune inventory, Character capabilities, and the Weave structure. It must not use omniscient knowledge of future or unexplored world content.

#### PA-VALID-002 — Reject structural errors
The editor must reject or clearly block activation for:

- Missing required Rune inputs.
- Incompatible connection types.
- Missing required selector or target context.
- Missing referenced Routine or Focus.
- Direct or indirect recursion.
- Exceeded active capacity.
- Use of a Rune the player does not own or has not unlocked.
- A Weave with no entry point.

#### PA-VALID-003 — Allow uncertain world assumptions
A player may save a movement route containing North even when a future Tile's North exit has not been explored. That uncertainty is resolved at runtime and may produce Movement Stop.

#### PA-VALID-004 — Warnings instead of errors where appropriate
The editor may warn that the current Character cannot presently use a Skill, lacks a tool, or has zero charges, while preserving the saved Weave for later use. It must distinguish warnings from structural errors.

### 13.2 Live editing

#### PA-EDIT-001 — In-game editing
All player-facing creation and editing of Weaves and Rune Sets must occur inside the game client. Development-engine graph tools are not an acceptable player interface.

#### PA-EDIT-002 — General edit availability
The player must generally be able to open and edit saved Weaves at any time.

#### PA-EDIT-003 — Safe application boundary
Where changing an executing Weave would invalidate an active context, the game must preserve the current execution snapshot and queue the edited version for a safe boundary.

#### PA-EDIT-004 — Combat snapshot
For pre-alpha, Weaves used by an active combat encounter must remain fixed for that encounter. Edits made during combat are saved but become active only after combat ends.

#### PA-EDIT-005 — Non-destructive tools
The editor must support undo, redo, duplication, and confirmation before destructive deletion of connected or referenced content.

---

## 14. Rune Authoring User Experience

### 14.1 Ease-of-use requirement

#### PA-UX-001 — Simple rules first
The default authoring experience must make common automation rules feel comparable in simplicity to Final Fantasy XII's Gambit system.

#### PA-UX-002 — Common behavior without wires
A player must be able to create common rules without manually wiring a large freeform graph.

A simple rule should read approximately as:

```text
[Subject or Trigger] [Condition] [Value] -> [Action or Routine]
```

Examples:

```text
Self | HP below | 50% -> Heal
Hostiles | Adjacent count at least | 2 -> Whirlwind
Node | Type equals | Iron -> Call Mine Target
Hostile | Detected | true -> Call Standard Combat
```

#### PA-UX-003 — Ordered priority list
Simple rules must be displayed as a reorderable priority list with visible enable state and validation status.

#### PA-UX-004 — Progressive disclosure
Advanced features such as multiple conditions, result branches, Routine calls, and explicit exits must be available without forcing every beginner rule to display all of that complexity.

### 14.2 Graph authoring

#### PA-UX-005 — Graph view inside the game
The pre-alpha must include an in-game graph view capable of showing and editing the Runes, connections, branches, calls, and exits underlying a Weave.

#### PA-UX-006 — Shared behavior model
The simple rule view and graph view must represent the same Weave behavior. A simple rule may expand into its graph representation rather than becoming an unrelated second scripting system.

#### PA-UX-007 — Typed connections
Graph connections must communicate compatible input/output types and prevent invalid connections.

#### PA-UX-008 — Rune palette
The editor must provide a searchable/filterable palette of currently available Runes grouped by understandable category.

#### PA-UX-009 — Unavailable Rune explanation
A Rune the player knows exists but cannot currently use may be shown as unavailable with the reason, such as missing Skill, not owned, zero charges, or capacity restriction. A completely undiscovered Rune need not be shown.

#### PA-UX-010 — Parameters
Selecting a Rune must expose its relevant parameters, such as threshold, quantity, Type filter, direction, action, target selector, priority, or exit.

### 14.3 Rune Set management

#### PA-UX-011 — Loadout manager
The player must have a screen for creating, naming, duplicating, selecting, and deleting Rune Sets.

#### PA-UX-012 — Assignment clarity
The Rune Set screen must clearly show the starting Focus, enabled Reflexes and their priority, referenced Routines, capacity usage, and any invalid or unavailable components.

#### PA-UX-013 — Start control
The player must be able to select a valid Rune Set and start automation without entering a development or debug interface.

---

## 15. Gameplay UI

### 15.1 Main play view

#### PA-UI-001 — World-first presentation
The current Tile and Character must remain the primary visual focus. Automation information must support play without turning the default game view into a raw programming console.

#### PA-UI-002 — Character status
The main HUD must show the Character's current health and any pre-alpha resources needed for manual or automated decisions, including the resource used by Heal and Forked Lightning.

#### PA-UI-003 — Tile identification
The HUD must show the current Tile name or identity and the current Map/Area or Seal.

#### PA-UI-004 — Exit display
Known North, South, East, and West exits must be visible through the HUD, map, overlay, or environment.

#### PA-UI-005 — Interaction feedback
The player must receive clear feedback when an interaction begins, succeeds, fails, becomes unavailable, or is interrupted.

#### PA-UI-006 — Floating failure messages
Concise runtime problems such as `No Pickaxe`, `Insufficient Mana`, `Target Lost`, or `No North Exit` must be visible near the relevant action or in a prominent notification area.

### 15.2 Automation status

#### PA-UI-007 — Automation state
The HUD must always make it clear whether automation is Off or Active.

#### PA-UI-008 — Selected Rune Set
When automation is active, the selected Rune Set name must be visible.

#### PA-UI-009 — Current behavior
The UI must be able to show the current Focus, active Reflex, active Routine, selected rule, current action, and most recent result at a readable summary level.

#### PA-UI-010 — Immediate stop
The player must always have immediate access to Stop Automation.

#### PA-UI-011 — Known-state overlay
An optional Rune/inspection overlay must be able to display current Tile bounds, known exits, known Entities, known Nodes, current automation target, and planned movement/action without revealing unknown information.

### 15.3 Combat UI

#### PA-UI-012 — Initiative display
Combat must display the known initiative order, current actor, and upcoming known actors without revealing concealed Entities.

#### PA-UI-013 — Turn resources
The current combatant's remaining AP and Movement Allowance must be visible.

#### PA-UI-014 — Movement preview
Manual combat must provide a readable preview of legal reachable movement, selected path, remaining allowance, collision restrictions, and destination facing where relevant.

#### PA-UI-015 — Action and target preview
Selecting a combat action must show its cost, legal targets, range, line-of-sight validity, target area or pattern, and expected affected Entities where knowable.

#### PA-UI-016 — Facing display
The current facing of combatants must be visually readable enough to support future front, flank, and back mechanics.

#### PA-UI-017 — Reaction presentation
When a manual Reaction is available, the player must receive a clear prompt and enough information to accept or decline it. Automated Reactions must identify the triggering Reflex and chosen Reaction.

#### PA-UI-018 — Automated turn explanation
During an automated Character turn, the UI must show at least the selected rule, why it passed, and the action being executed. Full trace details may remain in the debug panel.

### 15.4 Seal creation UI

#### PA-UI-019 — Seal creator
The game must provide an in-world or menu-based Seal creation interface that allows the player to stage resources, see their predicted influence, create the Seal, and enter it.

#### PA-UI-020 — Magical presentation
The Seal creation experience should communicate magical attunement or portal creation rather than resembling a technical random-map settings panel.

#### PA-UI-021 — Safe cancellation
The player must be able to cancel before final creation without losing staged resources.

---

## 16. Debugging and Execution Transparency

### 16.1 Player-readable explanation

#### PA-DEBUG-001 — Explain actions
The game must make it possible to understand why automation selected an action.

#### PA-DEBUG-002 — Rule evaluation summary
At a minimum, the player-facing explanation must identify:

- The Weave and rule evaluated.
- The current values used by the condition.
- Whether the condition passed or failed.
- The selected target category/selector result.
- The action and result.

### 16.2 Development debug panel

#### PA-DEBUG-003 — Full ordered trace
Development builds must provide a panel listing every Rune evaluation, condition result, target selection, action request, action result, Weave call, interruption, exit, combat event, and automation state change in exact execution order.

#### PA-DEBUG-004 — Timestamps
Every debug trace entry must include a timestamp or deterministic sequence timing sufficient to reconstruct execution order.

#### PA-DEBUG-005 — Context
Trace entries must identify the current Tile, current combat/turn where applicable, active Rune Set, Weave, rule, and relevant values.

#### PA-DEBUG-006 — Filtering
The debug panel should permit filtering by Weave, result, combat, movement, detection, and errors.

#### PA-DEBUG-007 — No silent failure
No Rune action, Weave exit, validation failure, Movement Stop, or runtime protection event may fail silently in development builds.

Example development trace:

```text
14:03:17.113 ENTER TILE: Dungeon Room 7
14:03:17.116 DETECT HOSTILES: 2 known
14:03:17.120 REFLEX 1 Emergency Heal: HP 78% < 25% = FAIL
14:03:17.121 REFLEX 2 Hostile Detected: 2 > 0 = PASS
14:03:17.122 CALL ROUTINE: Standard Combat
14:03:17.130 COMBAT START
14:03:17.131 INITIATIVE: Player, Goblin A, [concealed], Goblin B
14:03:18.001 PLAYER TURN: AP 5, Move 6
14:03:18.004 RULE Whirlwind: Adjacent Hostiles 2 >= 2 = PASS
14:03:18.005 ACTION Whirlwind: SUCCESS
```

---

## 17. Character, Entity, Item, and Skill Foundations

### 17.1 Character and Entity state

#### PA-ENTITY-001 — Common Entity foundation
Characters and enemies must use a common Entity model capable of supporting health, position, facing, collision footprint, initiative, AP, Movement Allowance, Skills, abilities, statuses, equipment, inventory where applicable, perception/visibility state, and future Traits/Attributes.

#### PA-ENTITY-002 — Open-ended statistics
The pre-alpha may use only the statistics it needs, but the system must not assume the current vault's Attribute or Sub-Attribute list is complete or final.

#### PA-ENTITY-003 — Dynamic combat properties
Abilities and Entities must be able to expose properties needed for future mechanics such as facing requirements, positional modifiers, reactions, statuses, ranges, target shapes, line of sight, and movement effects.

#### PA-ENTITY-004 — Hostility is state, not species
Whether an Entity is currently hostile, friendly, neutral, or otherwise relevant must be queryable current state rather than assumed solely from its species or Type. Detection and combat rules must use the Entity's current relationship/hostility state.

### 17.2 Items and inventory

#### PA-ITEM-001 — Inventory
The Character must have an inventory containing stackable resources, equipment, normal Items, and Rune Items or charges.

#### PA-ITEM-002 — Current-state queries
Rune conditions must be able to inspect current inventory facts such as `Iron quantity at least 50`, `Pickaxe equipped`, or `Healing Item available` when those facts are known to the Character.

#### PA-ITEM-003 — Equipment prerequisites
At least one pre-alpha action must require equipment. Mining an Iron Node should require a Pickaxe or equivalent tool.

#### PA-ITEM-004 — Loot
The Character must be able to obtain Items from at least one chest and defeated enemies.

### 17.3 Nodes and gathering

#### PA-GATHER-001 — Resource Nodes
Tiles must support harvestable Nodes with a Type, current availability, interaction range, output Items, and optional respawn/replenishment behavior.

#### PA-GATHER-002 — Manual and automated gathering
The Character must be able to gather from the same Node manually or through a Rune Action.

#### PA-GATHER-003 — Mining failure example
Attempting to mine a valid Iron Node without a Pickaxe must return `Failed: No Pickaxe`, display the message, consume no Node output, and allow the Weave to continue.

#### PA-GATHER-004 — Depletion and respawn
A Node may become temporarily depleted. Detection and gathering must use its current state rather than historical memory. A configured respawn may make it available later.

### 17.4 Skills and progression

#### PA-SKILL-001 — Use-based progression
At least one combat Skill and one gathering Skill must gain experience through successful use.

#### PA-SKILL-002 — Visible progress
The player must be able to see current Skill level or progress and observe it increase through play.

#### PA-SKILL-003 — Skill-to-Rune relationship
The pre-alpha must demonstrate at least one action Rune becoming available because the Character has learned or owns the corresponding Skill or ability.

#### PA-SKILL-004 — Same progression under manual and automated use
A successful action must grant the same type of Skill progress whether chosen manually or by automation.

### 17.5 Minimal crafting support

#### PA-CRAFT-001 — Future-compatible crafting
The item model must permit Items to be combined by recipes at a Station and permit Runes to be obtained through crafting or inscription in the future.

#### PA-CRAFT-002 — Pre-alpha minimum
A full crafting economy is not required. One simple Station and recipe may be included to demonstrate the interaction if useful, but crafting must not delay the core manual/automation loop.

---

## 18. Minimum Representative Pre-Alpha Content

The following content is a minimum test set, not the final game catalogue. Names may use placeholder art and data while retaining the required behavior.

### 18.1 Overworld

The authored Overworld must include enough connected Tiles to demonstrate:

- A settlement, workshop, or safe starting Tile.
- A road/path Tile.
- An outdoor resource Tile.
- An interior or cave/mine Tile.
- At least one transition between distinctly sized Tiles.

At least one Tile should be small, one corridor-like, one irregular or obstacle-rich, and one large enough for multi-enemy combat.

### 18.2 Seal

The pre-alpha must include one creatable Seal that:

- Opens through a magical portal.
- Is assembled from multiple handcrafted Tile templates.
- Uses variable Tile sizes/shapes.
- Has a reproducible generation identity.
- Accepts at least one resource influence.
- Contains enemies, Iron Nodes or another harvestable Node, and at least one chest or loot source.
- Includes a return portal on the Entrance Tile.

### 18.3 Enemies

At minimum, include:

1. A visible melee hostile.
2. A visible enemy with a distinct positioning or ranged behavior.
3. A hidden, invisible, or stealthed hostile that demonstrates internal initiative without premature UI or Rune knowledge.

Enemy behavior may be simple, but the combat system must treat them as content instances rather than hard-coded special cases.

### 18.4 Character actions and abilities

At minimum, include representative actions sufficient to prove:

- Basic single-target attack.
- Self-heal with a resource prerequisite.
- Whirlwind or equivalent self-centered multi-target attack.
- Forked Lightning or equivalent patterned multi-target Spell.
- One Reaction.
- Move within combat.
- End Turn.
- Mine.
- Open/loot.
- Move North, South, East, and West between Tiles.

Exact names, costs, damage, ranges, and cooldowns are provisional.

### 18.5 Items and resources

At minimum, include:

- Pickaxe or equivalent mining tool.
- Iron or equivalent gathered resource.
- Wood or another resource usable to influence Seal creation.
- One ordinary loot Item.
- One limited-use Rune or charged Rune capability.
- One chest/container.

### 18.6 Minimum Rune vocabulary

The pre-alpha must provide enough Runes to express the required scenarios. At minimum, this should cover:

#### Triggers/detected state

- Tile Entered or current Tile evaluation.
- Hostile Detected.
- Node Detected with Type selection.
- Combat Started or Character Turn.
- Health state.

#### Conditions/operators/values

- If.
- And.
- Less Than.
- Greater Than or Equal.
- Number.
- Percent.
- Current Health or Health Percent.
- Current ability resource.
- Inventory Item Count.
- Adjacent Hostile Count.
- Hostiles In Ability Pattern Count.

#### Selectors

- Nearest Known Hostile.
- Lowest-Health Known Hostile.
- Nearest Known Node of Type.
- Known Hostiles Adjacent.
- Known Hostiles in a selected ability pattern.

#### Actions

- Move North/South/East/West.
- Navigate to selected target or legal action range.
- Basic Attack.
- Heal.
- Whirlwind.
- Forked Lightning.
- Mine.
- Open/Loot.
- End Turn.
- Call Routine.

#### Flow/exits

- Return.
- Complete.
- Switch Focus.
- Stop.

### 18.7 Example starter Weaves

The pre-alpha should include editable starter examples so the player can learn by modifying working behavior.

#### Focus: Mining Route

```text
Route: North -> East -> South -> West -> repeat
On automation start away from route start: return to route start, then begin
```

#### Reflex: Hostile Detected

```text
Priority: High
When at least one known hostile is detected -> Call Standard Combat
Exit after combat: Return
```

#### Reflex: Iron Detected

```text
Priority: Below Hostile Detected
When an available Iron Node is detected -> Call Mine Target
Exit: Return
```

#### Reflex: Low Health

```text
When Health is below configured threshold
AND ability resource is sufficient
-> Heal or Call Recovery Routine
Exit: Return
```

#### Routine: Mine Target

```text
Select nearest known available Iron Node
Navigate into legal interaction range
Mine
Return
```

#### Routine: Standard Combat

```text
If two or more known hostiles are adjacent and Whirlwind is usable -> Whirlwind
Else if three or more known hostiles fit Forked Lightning and it is usable -> Forked Lightning
Else if a known hostile is outside basic attack range -> Move toward a legal attack position
Else if a known hostile is in range -> Basic Attack
Else -> End Turn
```

These examples are intended to prove behavior, not establish the final balance or final Rune list.

---

## 19. Persistence and Session Metrics

### 19.1 Persistence

#### PA-SAVE-001 — Local save
The pre-alpha must save meaningful progress locally.

#### PA-SAVE-002 — Required persisted state
At minimum, persistence must retain:

- Character location outside an unresolved combat action.
- Health/resources as appropriate.
- Inventory and equipment.
- Skill progress.
- Owned/unlocked Runes and limited-use counts.
- Saved Weaves.
- Saved Rune Sets and priorities.
- Current active/generated Seal identity and generated Map where applicable.
- Discovered Overworld and Seal Tile connections needed for navigation.

#### PA-SAVE-003 — Safe load state
Loading must restore a coherent playable state. Automation should load Off while preserving the selected Rune Set so the player chooses when to start it.

#### PA-SAVE-004 — Combat save boundary
Mid-action or mid-Reaction save/resume is not required for pre-alpha. Saving outside combat or at safe combat boundaries is sufficient.

### 19.2 Metrics

#### PA-METRIC-001 — Session rates
The game must be capable of tracking and displaying selected current-session or rolling rates such as:

- Skill experience per hour.
- Iron or another resource per hour.
- Enemies defeated per hour.
- Successful actions per hour.

#### PA-METRIC-002 — Metrics do not affect decisions
These historical rates are player feedback and must not be exposed automatically as Rune memory or conditions in pre-alpha.

---

## 20. Required End-to-End Acceptance Scenarios

The pre-alpha is not complete until the following scenarios work as integrated gameplay.

### Scenario A — Fully manual RPG play

1. Start with automation Off.
2. Move through multiple Overworld Tiles manually.
3. Enter a Tile with an Iron Node.
4. Equip or carry a Pickaxe and mine manually.
5. Enter combat manually.
6. Move, spend AP, split movement around an action, use an ability, use or decline a Reaction, and end the turn.
7. Defeat the enemies and return to exploration.

**Pass condition:** No Rune Weave is required to complete the scenario.

### Scenario B — Manual movement with automated Reflexes

1. Equip a Rune Set with no Movement Focus.
2. Enable Hostile Detected, Iron Detected, and Low Health Reflexes.
3. Start automation.
4. Move the Character between Tiles manually.
5. Enter a Tile containing Iron and a hostile.
6. The automation detects the hostile, resolves combat through the configured Routine, detects Iron, and mines it.
7. Manual Tile movement remains available because no Movement Focus owns it.

**Pass condition:** The player controls traversal while selected automation handles current-state responses.

### Scenario C — Full automated route

1. Equip a Rune Set containing the Mining Route Focus and the required Reflexes/Routines.
2. Start automation at the route start.
3. The Character follows the cardinal route.
4. Each entered Tile is rescanned from current Known State.
5. Hostiles trigger combat.
6. Iron triggers mining.
7. Ordinary failures display and continue.
8. The route repeats until the Character is defeated or the player stops automation.

**Pass condition:** The loop proceeds without player input and without relying on persistent Rune memory.

### Scenario D — Manual takeover and restart

1. Start full automation while the Character is moving along a route.
2. Issue a conflicting manual movement command.
3. Automation stops completely and the command executes.
4. Move manually to another discovered Tile.
5. Start automation again.
6. The runtime starts fresh, attempts to return to the defined route start, and begins the route at its first step.

**Pass condition:** No previous instruction pointer or Routine stack resumes.

### Scenario E — Movement Stop

1. Create or equip a route containing a required direction that is absent at runtime.
2. Start automation.
3. The Movement action fails.

**Pass condition:** The game reports the missing exit, enters Movement Stop, stops automation, and leaves the Character playable manually.

### Scenario F — Soft task failure

1. Detect an Iron Node while no Pickaxe is available.
2. Trigger the mining Reflex/Routine.

**Pass condition:** `No Pickaxe` is displayed and traced, the Node is unchanged, and automation continues to another rule rather than stopping globally.

### Scenario G — Tactical automated combat

1. Begin combat with at least three visible hostiles positioned so two are adjacent and three can fit a valid multi-target pattern.
2. Allow automation to control the Character's turn.

**Pass condition:** The Combat Routine evaluates deterministic priorities, selects a legal spatial action such as Whirlwind or Forked Lightning, spends the appropriate resources, and reevaluates remaining AP/movement afterward.

### Scenario H — Hidden combatant initiative

1. Enter a Tile containing visible hostiles and one concealed hostile.
2. Start combat.
3. Confirm internally that the concealed hostile has a fixed initiative position.
4. Draw it into visible involvement or cause it to reveal itself.

**Pass condition:** It acts at its pre-established place and was not prematurely exposed through the player-facing initiative UI or Rune selectors.

### Scenario I — Rune validation

1. Attempt to add an unowned ability Rune.
2. Attempt an incompatible graph connection.
3. Create a recursive Routine chain.
4. Create a structurally valid North movement step for a future unknown Tile.

**Pass condition:** The first three are blocked or invalidated with specific reasons. The uncertain North step is allowed and handled at runtime.

### Scenario J — Limited-use Rune

1. Equip a Rune Set containing a charged limited-use Action Rune.
2. Trigger the action successfully until its uses reach zero.
3. Trigger its rule again.

**Pass condition:** Successful uses reduce the count, failed prerequisites do not, the Weave remains saved at zero, and lower-priority behavior may proceed when the Rune is unavailable.

### Scenario K — Seal creation and influence

1. Collect or receive the resource used for Seal influence.
2. Stage it in the Seal creator.
3. Observe the predicted influence.
4. Create and enter the Seal.
5. Traverse a generated Map containing several handcrafted variable-size Tiles.
6. Return through the Entrance portal.

**Pass condition:** The Seal is a coherent magical realm, its Map is reproducible from its identity and inputs, and the influence is observable in the generated theme/content.

### Scenario L — Save and reload

1. Create custom Weaves and a named Rune Set.
2. Gain Skill experience, Items, and a limited-use Rune count.
3. Generate a Seal.
4. Save and close.
5. Reload.

**Pass condition:** The required state is restored coherently, automation is Off, and the selected Rune Set remains available to start.

---

## 21. Deferred Decisions That Must Remain Replaceable

The following are intentionally unresolved. The pre-alpha may use reasonable placeholders, but the implementation must not spread provisional values or assumptions so widely that later design requires replacing the core game.

- Final game engine and final platform list.
- Final input scheme and controller/mobile adaptation.
- Final Tile-transition visual effect.
- Final combat initiative formula.
- Final AP, Movement Allowance, damage, healing, resource, cooldown, and Reaction values.
- Final facing, flanking, backstab, cover, line-of-sight, stealth, and visibility rules.
- Final health-at-zero, death, respawn, loss, fleeing, and surrender rules.
- Final Character Attributes, Sub-Attributes, Traits, Skills, classes, and progression curves.
- Final Rune acquisition sources, rarity, upgrade system, and capacity formula.
- Final limited-use Rune consumption fiction and replenishment economy.
- Final Seal lifetime, number of concurrent Seals, collapse rules, Boss requirements, repopulation, and repeat rewards.
- Final Shroud, Search, Survey, and hidden-Tile mechanics.
- Final crafting, Scrapping, Mysticism, recipe, vendor, and economy systems.
- Final online Seal Scroll sharing or trading.
- Final content catalogue and visual/audio production scope.

These deferred areas must be represented through replaceable rules, content, or tuning rather than assumptions embedded into unrelated behavior.

---

## 22. Pre-Alpha Completion Standard

The pre-alpha is complete when it demonstrates a coherent miniature Rune MUD session from launch through save/reload:

1. The player explores a multi-Tile authored Overworld manually.
2. The player gathers and fights through shared manual actions.
3. The player creates Weaves and Rune Sets inside the game using an accessible Gambit-like rule interface and a usable graph view.
4. The player runs a mixed-control configuration and a full-automation configuration.
5. Rune execution is deterministic, current-state based, target-generic, validated, observable, and protected from recursion or runaway evaluation.
6. Turn-based combat supports fixed initiative, AP, split Movement Allowance, Reactions, collision, facing, line of sight, manual turns, and automated turns.
7. The player creates and enters a resource-influenced procedural Seal assembled from handcrafted variable-size Tiles.
8. Character Skill progress, Items, Runes, Weaves, Rune Sets, and Seal state persist appropriately.
9. The debug trace can explain every automated decision in execution order.
10. New content can be added to the established systems without redefining what a Tile, action, combat encounter, Rune, Weave, Rune Set, or Automation Runtime fundamentally is.

This document defines the pre-alpha product baseline. It is not the final full-game specification, but the completed pre-alpha should provide a stable foundation on which the remaining content, progression, economy, UI refinement, and advanced mechanics can be designed without large-scale reconstruction.
