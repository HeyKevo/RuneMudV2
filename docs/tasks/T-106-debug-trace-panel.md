# T-106 — Development trace panel

- **Phase:** 9 — Transparency and debugging
- **Depends on:** T-105, T-007
- **Requirements:** PA-DEBUG-003, PA-DEBUG-004, PA-DEBUG-005

## Goal
Give development builds a panel listing every automation and combat event in exact execution order.

## Scope
- List every Rune evaluation, condition result, target selection, action request, action result, Weave call, interruption, exit, combat event, and automation state change, in exact order.
- Show a timestamp or deterministic sequence timing on every entry.
- Show context per entry: current Tile, current combat and turn where applicable, active Rune Set, Weave, rule, and relevant values.
- Make the panel a development build feature, distinct from the player-facing explanation.
- Reproduce a trace comparable in detail to the specification's example trace.

## Out of scope
- Filtering (T-107).

## Acceptance criteria
- [ ] Every listed event type appears in the panel in exact execution order.
- [ ] Each entry carries timing and full context.
- [ ] The panel is structurally separate from player-facing output.
- [ ] A representative session produces a trace matching the specification example in kind and detail.

## Verification
- Run a session covering Tile entry, detection, Reflex evaluation, a Routine call, combat start, initiative, a turn, and an action; compare the trace against the specification example.

## Invariants to preserve
- Trace entries must identify current Tile, combat and turn context, active Rune Set, Weave, rule, and relevant values.
