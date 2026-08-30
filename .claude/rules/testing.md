# Rune MUD Testing Rules

Verification must prove customer-visible behavior and foundational invariants, not only compilation. Use the project's chosen test tools once established; these rules do not prescribe a framework.

## Requirement-driven testing

- Identify the applicable `PA-*` requirements before writing or updating tests.
- Prefer tests that name or document the requirement they protect when practical.
- Add regression tests for fixed defects that could recur.
- Do not encode deliberately deferred tuning values as permanent product contracts unless the specification requires the exact value.
- When using representative pre-alpha content, test the behavior/category rather than accidentally asserting that the representative list is exhaustive.

## Deterministic simulation coverage

Prioritize automated tests for deterministic behavior that can run without rendering:

- Rune rule priority and Pass/Fail evaluation.
- Combined conditions and lower-priority fallback when a higher rule is invalid/unavailable.
- Selector behavior against Known State.
- Action result propagation: Success, Failed, Unavailable, Interrupted, Cancelled, and reason data.
- Focus/Reflex/Routine entry, calls, exits, interruption, fresh reevaluation, and no instruction-pointer resume.
- Direct and indirect recursion rejection.
- Actionless-loop/runaway protection.
- Movement Stop hard-failure behavior.
- Automation stop and fresh restart behavior.
- Route return-to-start and route-start failure behavior.
- Rune ownership, unlock, validation, and limited-use/charge behavior.
- Rune Set save/load and deterministic priority preservation.

## Knowledge isolation

Include tests proving the Rune engine cannot act on information outside Character Known State.

At minimum, verify cases equivalent to:

- A concealed/invisible enemy exists but is not detected -> hostile selectors cannot return it.
- A hidden Node exists but is not known -> gathering automation cannot target it.
- Detection reveals an entity -> the entity becomes eligible for appropriate selectors/actions.
- Development omniscient state does not leak into player/Rune queries.

Do not satisfy these tests by hiding information only in the UI; the decision layer itself must be isolated.

## Manual/automation parity

For shared actions, verify manual and automated requests resolve through the same gameplay rules.

Representative parity cases should include:

- Movement/navigation legality.
- Gathering prerequisites and output.
- Ability/Skill costs and availability.
- Combat action legality and result.
- Item use.
- Skill/progression gain from successful actions.

A manual path and automation path must not produce different rules merely because their command source differs.

## Control-state tests

Verify the distinction between assisted play and full manual takeover:

- Rune Set has no Movement Focus; player moves manually -> unrelated enabled Reflexes/Routines remain available.
- Automation owns Movement; player issues conflicting manual movement -> entire Automation Runtime stops and the manual command proceeds.
- Automation is stopped -> no automatic evaluation/actions continue.
- Automation restarts -> fresh runtime and fresh Known State evaluation, with no stale call/instruction state.

## Combat tests

Test the combat state model independently from final balance values.

Protect these invariants:

- Combat occurs in the current Tile geometry.
- Initiative is fixed for all relevant Tile entities for the encounter.
- An entity drawn into participation later uses its already-established initiative.
- Movement Allowance and Action Points are separate resources.
- Movement can be split across a turn until allowance is exhausted.
- Reactions trigger only when legal and consume whatever provisional resources/rules the current implementation defines.
- Entities block movement according to collision/occupancy rules.
- Unknown concealed entities are not targetable merely because they have encounter initiative.
- Manual and automated turns use the same legal action evaluation.
- Combat Weave edits made during combat do not alter the active encounter snapshot; they apply after the safe boundary.

Facing, flanking, backstab, line-of-sight formulas, and other deferred mechanics should receive tests when implemented, but do not freeze provisional numerical formulas as final design.

## Tile and world tests

Verify:

- A Tile is independent of its pixel dimensions and may use variable/irregular geometry.
- A Tile exposes no more than one normal exit per cardinal direction.
- Tile transitions update current Tile identity correctly.
- Intra-Tile automated navigation reaches legal interaction range without player-authored pixel footsteps.
- Map navigation uses discovered/known connectivity as required by the applicable feature.
- Content belongs to Tiles rather than directly to a Map/Area.

## Seal generation tests

Where generation is deterministic for a seed/configuration, test reproducibility.

Verify at minimum:

- Generated Maps use multiple handcrafted Tile templates.
- Connections are legal and traversable.
- Variable Tile sizes/shapes are accepted.
- The Entrance Tile/return mechanism exists.
- The configured resource influence materially affects eligible generation/content according to the current pre-alpha implementation.
- Adding a new Tile/content definition does not require changing assumptions that the representative set is exhaustive.

## Persistence tests

Verify durable state round-trips coherently, including the portions implemented from the specification.

Critical invariants:

- Saved Weaves and Rune Sets preserve their structure/priorities.
- Rune ownership/charges and meaningful progression persist.
- Required discovered Tile connections persist.
- The selected Rune Set may persist.
- Automation loads Off.
- A transient Automation Runtime/instruction pointer is not restored as running execution.

## UI and visual verification

- UI behavior that transforms or edits Rune data must be backed by model-level tests where practical.
- Verify the simple Gambit-like rule editor and advanced graph editor produce equivalent canonical behavior for the same rule.
- Validate visual/gameplay integration in the running client once a reliable run recipe exists.
- Check Tile bounds/exit overlays, combat initiative/AP/Movement presentation, Known State overlays, validation messages, and automation trace/explanation against actual simulation state.
- Placeholder art is acceptable; broken readability or misleading state presentation is not.

## Debug trace verification

Development builds must make Rune decisions diagnosable.

Where practical, test that traces identify:

- Timestamp/order.
- Current Tile and combat/turn context.
- Active Rune Set and Weave.
- Evaluated condition and relevant values.
- Selector result without leaking unknown state into player-facing traces.
- Selected action/result/reason.
- Exit, interruption, Movement Stop, validation, and runaway-protection events.

No core Rune execution or hard-failure event should fail silently in development builds.

## Completion standard

Before declaring a scoped task complete:

1. Run the relevant automated tests that exist.
2. Run the applicable build/static validation.
3. Exercise the affected end-to-end path when a runnable client/harness exists.
4. Report exactly what was run and what was not run.
5. Identify remaining requirement gaps or deferred dependencies rather than implying unimplemented behavior is complete.
