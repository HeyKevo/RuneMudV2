# Rune MUD Architecture Rules

Use these rules to keep the pre-alpha extensible while leaving implementation technology to the coding agent. The product specification defines behavior; these rules define boundaries that prevent accidental product lock-in.

## General structure

- Prefer clear domain boundaries over scene- or UI-owned gameplay logic.
- Keep core simulation behavior testable without rendering whenever practical.
- Presentation may observe and visualize simulation state, but sprites, animations, widgets, and scene hierarchy must not become the sole source of gameplay truth.
- Do not duplicate authoritative gameplay state across presentation, automation, and simulation layers.
- Use stable content-definition identities where persistence requires them, but never expose persistent runtime Entity identities as a player-facing Rune targeting mechanism.

## Shared action model

- Implement one authoritative gameplay action path for each capability.
- Manual input and Rune automation must request the same underlying movement, interaction, gathering, inventory, Skill, spell/ability, item, combat, and Reaction behavior.
- Do not create separate manual-versus-automation rules that can drift in cost, legality, hit outcome, progression, or prerequisites.
- An action request must validate against current authoritative state before it resolves.
- Action results must be explicit enough for UI, Rune flow, tests, and debug tracing to observe the outcome and reason.

## Character knowledge boundary

- Put an enforceable boundary between complete world state and Rune-visible Known State.
- Rune selectors, conditions, triggers, and debugging intended to explain Rune decisions must consume the Character-facing knowledge model, not unrestricted simulation internals.
- Perception/detection converts eligible world information into Known State; automation evaluates the result.
- Keep development-only omniscient diagnostics visually and structurally distinct from player/Rune information.

## World model

- Model `Map/Area -> Tile -> contents` explicitly.
- Tile identity and graph connectivity must not depend on visual pixel dimensions.
- Treat cardinal exits as logical connections independent of how a door, tunnel, path, stair, bridge, or transition is rendered.
- Keep intra-Tile pathing separate from inter-Tile route selection: a Rune chooses intent/target/direction, while pathing determines legal physical movement inside the Tile.
- Do not require the Rune author to supply pixel coordinates or individual footstep instructions for ordinary navigation.
- Support irregular collision bounds and variable-size Tiles without special-casing large Tiles into multiple gameplay rooms.

## Seal generation

- Generate Seal Maps by selecting/connecting handcrafted Tile modules through compatible placement/exit rules.
- Keep generation inputs, Tile metadata, content weighting, and seed/state separate enough that additional biomes, modules, modifiers, and resource influences can be added later.
- Do not make the current representative forest/resource influence the only supported generation category.
- Preserve compatibility with deterministic seed-based recreation where practical, even though online Seal sharing is not required for pre-alpha.

## Combat model

- Keep combat as a state of the current Tile rather than loading an unrelated abstract battlefield model.
- Maintain fixed encounter initiative independently from whether an entity is currently revealed or actively participating.
- Separate Movement Allowance from Action Points in the combat state model.
- Represent Movement Allowance consumption so movement can be split across multiple movement segments in one turn.
- Represent Reactions as first-class combat opportunities/events rather than as ad hoc exceptions inside individual abilities.
- Make legal movement, occupancy, facing, line of sight, target geometry, costs, statuses, and future positional rules extensible data/logic boundaries.
- Do not hard-code final formulas for facing, flanking, backstab, line of sight, armor, damage types, status effects, death, fleeing, or cover until specified.

## Rune content model

- Treat Rune definitions as extensible content/data, not a closed language encoded only as hard-coded enums or switch statements.
- The runtime may use internal discriminators/types, but adding a new Rune/content definition should not require redesigning the evaluator.
- Preserve generic categories such as trigger, condition, value, selector, operator, action, flow/call, and exit while allowing new concrete Runes to be registered.
- Model ownership/unlock/charges separately from the structural definition so saved Weaves can remain coherent when a limited-use Rune reaches zero charges.
- Keep authoring-time validity distinct from runtime availability.

## Weave representation

- Use one canonical behavior representation for the simple ordered-rule UI and advanced graph UI.
- Do not implement the Gambit-like rule builder and graph editor as independent scripting engines.
- The canonical model must preserve deterministic rule priority, typed inputs/outputs, calls, result branches, and exits.
- Represent Focus, Reflex, and Routine role explicitly without constraining saved Weaves to a fixed catalogue.
- Validate the Routine call graph for direct and indirect recursion before activating/saving an executable configuration.
- Keep transient runtime execution state separate from saved Weave definitions.

## Runtime lifecycle

- Starting automation creates a fresh runtime from the selected saved Rune Set and current Known State.
- Stopping automation destroys transient runtime execution state; persistence must not serialize an active instruction pointer or hidden call stack for later resume.
- A Return exit schedules reevaluation of the receiver rather than restoring an old program counter.
- Evaluation must have a safe yield/runaway guard when no action, wait, exit, or state progression occurs.
- Do not implement polling loops that busy-spin. Exploration behavior should respond to meaningful state/events; combat behavior responds to turn/reaction decision points.

## Failure model

- Preserve the distinction between structural validation errors, runtime action failures, runtime unavailability, interruption/cancellation, and Movement Stop.
- Ordinary failures must remain observable without automatically terminating the entire runtime.
- Movement Stop is a distinct hard-failure state with a clear player-visible reason.
- Never turn an unexpected implementation exception into a gameplay `Success` or silently skip it.

## Data-driven extensibility

Keep these systems open for later expansion:

- Runes and Rune acquisition sources.
- Weaves and Rune Set capacity rules.
- Attributes, Sub-Attributes, Traits, Skills, classes/training if later defined.
- Abilities, spells, Items, equipment, consumables, charges.
- Entities, enemies, NPCs, Nodes, interactables, statuses.
- Tile templates, Biomes, Seal modifiers and generation influences.
- Combat target patterns, reactions, positional mechanics, damage/resistance rules.
- UI categories, filters, and content presentation driven by the underlying registries/data rather than fixed counts.

Representative pre-alpha entries must not become maximum counts or exhaustive enums.

## Persistence

- Persist durable player/game state defined by the specification: relevant inventory/equipment, progression, discovered navigation state, saved Weaves/Rune Sets, Rune ownership/charges, Seal state required for coherent reload, and other explicit persistent state.
- Load with automation Off while preserving the selected Rune Set.
- Do not persist a running Automation Runtime for mid-instruction continuation.
- Use versionable persistence structures so adding future data does not require discarding saves during normal development unless unavoidable.

## Deferred decisions

- If a deferred feature needs an interface to unblock work, create the smallest replaceable abstraction consistent with the specification.
- Do not invent final product semantics for death, fleeing, final Seal lifecycle, final capacity formula, full crafting economy, classes, final Attribute catalogue, final combat formulas, or final content counts.
- Record consequential technical decisions in the repository in the project's established decision-document format if one exists; do not create a new bureaucracy unless useful.
