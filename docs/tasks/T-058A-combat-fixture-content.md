# T-058A — Combat test-fixture content

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-058, T-019, T-020A
- **Requirements:** PA-COMBAT-004, PA-COMBAT-011, PA-ENTITY-004

## Goal
Supply the minimum labeled fixture Entities Phase 5 needs to exercise combat, without quietly creating
production content that Phase 11 would later have to replace.

## Scope
- Author clearly labeled **test fixture** Entity definitions: a melee hostile, a ranged or repositioning
  hostile, and a concealed hostile.
- Give each a data-driven behavior profile consumed by the generic turn driver in T-060A, expressed as
  ordered priorities rather than code.
- Mark fixture definitions distinctly in the registry so they can be excluded from shipping content and
  identified in an audit.
- Provide a fixture Tile layout with two adjacent hostiles and three fitting a valid multi-target pattern.
- Ensure hostility comes from relationship state so a neutral instance of the same definition is possible.

## Out of scope
- Representative shipping enemy content (T-116), which extends or replaces the data only.
- Enemy turn-driving logic (T-060A).
- Final balance and behavior design.

## Acceptance criteria
- [ ] Three fixture hostiles exist as data, each with a data-driven behavior profile.
- [ ] Fixture definitions are marked as fixtures and are distinguishable from shipping content.
- [ ] No gameplay code branches on a fixture definition ID.
- [ ] The fixture layout provides two adjacent hostiles and three fitting a pattern.
- [ ] A neutral instance of a hostile definition is expressible through relationship state.

## Verification
- Tests: fixture registration and marking, behavior profiles loading as data, absence of definition-ID
  branches in combat code, layout adjacency and pattern fit, and neutral-instance construction.

## Invariants to preserve
- A task claiming production-facing behavior may not be completed through a fixture.
- Representative and fixture content are never treated as maximum counts or closed enums.
