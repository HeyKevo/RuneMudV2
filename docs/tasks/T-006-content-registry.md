# T-006 — Content definition registry foundation

- **Phase:** 0 — Project foundation
- **Depends on:** T-004
- **Requirements:** PA-CORE-006, PA-RUNE-002, PA-ENTITY-002

## Goal
Create the generic mechanism by which every later catalogue (Runes, abilities, Items, Nodes, Entities, Tile templates, Biomes, statuses) is registered and looked up by a stable definition id.

## Scope
- Define a stable content-definition identity type and a registry mapping id to definition.
- Support registration from data files and/or code without the registry knowing concrete categories in advance.
- Provide typed lookup, enumeration, and filtered queries suitable for driving data-driven UI lists.
- Fail loudly on duplicate ids and on unknown-id lookups.

## Out of scope
- Any specific catalogue content.
- Runtime entity instance identity (T-018).

## Acceptance criteria
- [ ] A new definition category can be added without editing the registry itself.
- [ ] Duplicate id registration is rejected with a clear error.
- [ ] Definitions are enumerable and filterable so UI categories and counts come from data.

## Verification
- Tests: registration, duplicate rejection, unknown lookup, enumeration, and adding a new category without modifying registry code.

## Invariants to preserve
- Representative pre-alpha entries must never become maximum counts or closed enums.
- Content-definition identity is separate from persistent runtime Entity identity, which must never be a player-facing Rune targeting mechanism.
