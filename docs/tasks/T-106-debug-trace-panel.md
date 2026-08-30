# T-106 — Development trace panel

- **Phase:** 9 — Transparency and debugging
- **Depends on:** T-105, T-007
- **Architecture contracts:** RM-ARC-004, RM-ARC-005, RM-ARC-006, RM-ARC-007, RM-ARC-010, RM-ARC-014
- **Requirements:** PA-DEBUG-003, PA-DEBUG-004, PA-DEBUG-005

## Goal
Give development builds a panel listing every automation and combat event in exact execution order.

## Scope
- List every Rune evaluation, condition result, target selection, action request, action result, Weave call, interruption, exit, combat event, and automation state change, in exact order.
- Show a timestamp or deterministic sequence timing on every entry.
- Show context per entry: current Tile, current combat and turn where applicable, active Rune Set, Weave, rule,
  and relevant values.
- Display and filter on the structured fields the revised runtime contracts add:
  - decision-cycle ID;
  - Known State version;
  - coalesced event reasons;
  - attempted and suppressed rule IDs;
  - action lifecycle stage;
  - turn-authority and reaction-authority context;
  - combat configuration snapshot ID;
  - the control-claim conflict recorded on a manual takeover.
- Make the panel a development build feature, distinct from the player-facing explanation.
- Reproduce a trace comparable in detail to the specification's example trace.

## Out of scope
- Filtering (T-107).

## Acceptance criteria
- [ ] Every listed event type appears in the panel in exact execution order.
- [ ] Each entry carries timing and full context.
- [ ] Every listed structured field is displayable and filterable.
- [ ] A soft-failure fallthrough is diagnosable from the panel alone: the cycle ID, the suppressed rule, and
      the rule selected instead are all visible.
- [ ] A manual takeover shows which control claims conflicted.
- [ ] The panel is structurally separate from player-facing output.
- [ ] A representative session produces a trace matching the specification example in kind and detail.

## Verification
- Run a session covering Tile entry, atomic detection commit, Reflex evaluation, a suppressed soft failure and
  its fallthrough, a Routine call, combat start, initiative, a turn, an action lifecycle, a Reaction
  opportunity, and a manual takeover; compare the trace against the specification example and confirm every
  structured field is populated.

## Invariants to preserve
- Trace entries must identify current Tile, combat and turn context, active Rune Set, Weave, rule, and relevant values.
