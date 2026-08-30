# Rune MUD Product Contract

These are standing product invariants for pre-alpha implementation. They summarize the authoritative specification; when detail is needed, read `docs/Rune_MUD_Pre-Alpha_Specification.md` and follow its `PA-*` requirements.

## Authority

- The pre-alpha specification is authoritative.
- Do not reintroduce superseded concepts: Possession, action/twitch combat, automation-only Seal control, mandatory Roam, mandatory Shroud clearing before automation, fixed closed Weave taxonomies, or the abandoned per-Rune millisecond polling model.
- Current lists of Runes, Skills, Attributes, Traits, Items, Nodes, Entity types, Biomes, abilities, statuses, target shapes, and combat mechanics are examples, not final limits.

## Core product identity

- Rune MUD is a graphical MUD-inspired RPG combining manual play, optional Rune automation, and incremental progression.
- Manual and automated play operate the same Character in the same simulation.
- Anything automation does must obey the same legal gameplay rules, prerequisites, costs, information limits, and outcomes as the equivalent manual action.
- Common automation must retain Final Fantasy XII Gambit-like ease: simple ordered condition-to-action rules first, advanced composition through progressive disclosure.

## World and Tile model

- The Overworld is an authored persistent game world, not a menu or staging screen.
- Seals are magical portals/bindings that lead to independently generated magical realms; they are not science-fiction simulations.
- A Map/Area is a connected collection of Tiles. Towns, forests, caves, dungeons, and Seals are Maps/Areas, not single Tiles.
- A Tile is one discrete MUD-room-like gameplay location. It may be tiny, huge, rectangular, irregular, corridor-shaped, organic, or otherwise variable in physical size and shape.
- A Tile is not an art-grid cell. Pixel-art construction units do not constrain gameplay Tile dimensions or movement.
- A Tile may contain multiple Entities, Nodes, Items, chests, hazards, obstacles, and interactables.
- A Tile may have zero to four normal inter-Tile exits: at most one North, one South, one East, and one West.
- Movement inside a Tile is continuous and gridless.
- Entities and solid geometry physically affect legal movement.
- Rune reasoning about ordinary detected contents and exits is Tile-local unless a Rune explicitly has broader scope.
- Seal Maps are assembled from handcrafted variable-size Tile modules through compatible cardinal connections and generation rules.

## Presentation

- Use high-detail 2D pixel art with a fixed orthographic, high-angle three-quarter top-down presentation.
- Do not add perspective scaling or camera rotation.
- Support continuous eight-directional Character movement, Y-depth sorting, separate collision geometry, foreground occlusion handling, and modern 2D lighting/particle capability.
- Preserve the same camera and rendering rules across towns, wilderness, interiors, caves, dungeons, ruins, and Seals.

## Manual control and automation

- The same Character is manually controllable in the Overworld and in Seals.
- Automation is optional. The player can play fully manually, use selected automation, or use a complete automated Rune Set.
- A Rune Set may intentionally omit Movement automation while Reflexes/Routines remain enabled. In that configuration, manual movement is expected and does not disable unrelated automation.
- If the player issues a manual command that conflicts with behavior currently owned by automation, accept the command and perform a full manual takeover: stop the entire Automation Runtime, then execute the manual command.
- Stopping automation discards transient runtime position, active call position, and interrupted instruction state.
- Restarting automation creates a fresh runtime, reloads the selected Rune Set, rescans current Known State, and begins from Weave entry behavior. Never resume an old instruction pointer.
- For pre-alpha route Movement, restarting away from the route start attempts to return to the defined route start through known legal Tile connections, then starts the route from its first step.

## Character knowledge

- Rune automation may reason only from Known State legitimately available to the Character.
- Do not expose concealed, invisible, hidden, undiscovered, or otherwise unknown world state to Rune selectors or decision logic.
- Detection/perception must produce the context needed for target-dependent actions.
- The Rune decision engine does not maintain historical gameplay memory such as prior Tile contents or run counters.
- Use current state for decisions, such as inventory quantity, current health, equipment, statuses, current Tile contents, and known exits.
- Historical rates and totals may exist as player analytics but are not Rune decision memory unless a future specification explicitly adds that feature.

## Combat contract

- Combat is turn-based, tactical, gridless, and occurs directly inside the current Tile using that Tile's geometry.
- When combat begins, relevant entities already on the Tile use the encounter. Neighboring Tiles do not send entities into the fight.
- Normal Tile exits are not ordinary movement destinations while combat is active.
- Initiative is established for every relevant entity on the Tile and remains fixed for the encounter. An entity drawn into active participation later uses the initiative already assigned to it.
- Combat uses separate Action Points and Movement Allowance.
- Movement Allowance may be split across a turn as often as legal until exhausted.
- Reactions may occur outside the reacting entity's normal turn when their trigger and resources permit.
- Characters occupy space and block movement.
- The combat framework must support future facing, flanking, backstab, line-of-sight, concealment, target-shape, status, reaction, and positional mechanics without assuming the current representative set is complete.
- Hidden/stealthed entities may exist in the encounter and initiative without becoming Known State until legitimately detected.
- Manual and automated combat choose from the same legal actions and resolve through the same rules.

## Rune and Weave contract

- Rune Weaves have three fundamental roles: Focus, Reflex, and Routine.
- Weaves are freely created and named; do not implement a fixed catalogue of one Weave per hard-coded category.
- Only one Focus owns normal automated activity at a time.
- Enabled Reflexes are deterministic and priority ordered. The highest-priority eligible action-producing Reflex acts first.
- Only one action-producing Reflex controls the Character at a time.
- A higher-priority Reflex may interrupt lower-priority work. Interrupted work is not resumed at its old instruction pointer.
- Routines may call other Routines only through an acyclic call graph. Reject direct and indirect recursion.
- Every Weave has exactly one entry point.
- Conditions resolve Pass or Fail. A failed condition skips its dependent behavior and evaluation continues.
- Ordinary action failures and unavailable actions report a result/reason and continue unless an explicit hard-failure rule applies.
- Movement Stop is a hard failure: stop the Automation Runtime and alert the player.
- Actions and called Weaves support result states including Success, Failed, Unavailable, Interrupted, and Cancelled, with a useful reason when applicable.
- Pre-alpha Weave exits are Return, Complete, Switch Focus, and Stop.
- Return means fresh reevaluation of the receiving activity using current state, never resuming an instruction pointer.
- Rune rules must target dynamic selectors/current context, never persistent runtime Entity IDs.
- An action requiring a target is not executable until valid known target context exists.
- The runtime must detect actionless runaway evaluation and yield/report instead of freezing or consuming uncontrolled processing.

## Rune ownership and progression

- Some foundational Runes may be universal.
- Other Runes may be granted by Skills, abilities, spells, training/classes if later defined, Items, quests, crafting, or other progression sources.
- Abilities such as Whirlwind or Lightning Bolt may themselves be represented as usable Action Runes when the Character has the corresponding capability.
- Support both reusable/unlimited Rune capabilities and limited-use/charged Rune capabilities.
- A Weave cannot author with a Rune the Character does not own/unlock. Runtime uncertainty about the world is different and must remain allowed where the Character cannot know the answer ahead of time.
- The architecture must support an automation capacity/maximum system without prematurely fixing the final formula.

## Authoring and editing UX

- All player-facing Weave and Rune Set creation/editing occurs inside the shipped game client, not in the game engine editor.
- The default experience is an ordered, readable Gambit-like rule builder. Common rules must not require wiring a freeform graph.
- Provide an advanced graph view for complex composition, but it must represent the same underlying Weave behavior as the simple rule view.
- Use progressive disclosure for multiple conditions, result branches, Routine calls, and exits.
- Support validation based only on information the Character/player can legitimately attest at authoring time.
- Reject structural errors such as missing required inputs, invalid connections, missing referenced Weaves, recursion, exceeded active capacity, unavailable/unowned Runes, or missing entry points.
- Allow uncertain future world assumptions, such as a route requesting North in an unexplored future Tile; resolve them at runtime.
- Weaves are generally editable at any time. When an active context requires a stable snapshot, save edits for the next safe boundary. Combat uses a fixed Weave snapshot for the current encounter in pre-alpha.

## Scope discipline

- Build the smallest representative content needed to prove the system and its extensibility.
- Do not finalize deferred product decisions merely because a placeholder value is needed.
- Keep provisional tuning values replaceable.
