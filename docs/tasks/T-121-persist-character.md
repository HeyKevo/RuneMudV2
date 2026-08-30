# T-121 — Persist character, inventory, equipment, and Skills

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-120
- **Requirements:** PA-SAVE-002, PA-SKILL-002, PA-ITEM-001

## Goal
Persist the Character's durable state so progression survives a reload.

## Scope
- Persist the Character's location outside an unresolved combat action, plus current Map or Seal.
- Persist health and resources as appropriate.
- Persist inventory contents, stack quantities, and equipped Items.
- Persist Skill progress and levels.
- Restore all of it coherently on load.

## Out of scope
- Rune and Weave state (T-122) and world state (T-123).

## Acceptance criteria
- [ ] Location, current Map or Seal, health, and resources restore correctly.
- [ ] Inventory quantities and equipped Items restore exactly.
- [ ] Skill progress restores and continues to accumulate.
- [ ] Loading places the Character in a coherent playable state.

## Verification
- Tests: round-trip of each section. Client run: gain Skill experience and Items, save, reload, and confirm they persist.

## Invariants to preserve
- Loading must restore a coherent playable state.
