# T-057A — Generic ability effect model

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-057, T-028
- **Architecture contracts:** RM-ARC-011
- **Requirements:** PA-COMBAT-022, PA-COMBAT-026, PA-COMBAT-029, PA-CORE-006

## Goal
Let abilities produce their outcomes from data-defined effects, so adding an ability never adds a branch to
the combat resolver.

## Scope
- Define an effect definition model an Ability composes one or more of.
- Provide a pre-alpha effect registry covering at minimum: damage, healing, resource change, a status
  application and removal extension point, a forced-movement extension point, and ordered composite effects.
- Resolve effects against a resolved target set, so multi-target behavior comes from target-set resolution
  plus the same application, not from ability-specific loops.
- Keep damage, healing, and resource formulas provisional and data-driven.
- Register effects through the content registry so a new effect kind can be added without redesigning the
  Ability or action pipeline.
- Trace each applied effect with its target, kind, and resulting change.

## Out of scope
- Specific ability content (T-058).
- Final damage, status, and forced-movement rules, which are deferred.
- Target shape geometry (T-056).

## Acceptance criteria
- [ ] An Ability is fully described by its declared effects with no ability-ID branch in the resolver.
- [ ] A single-target and a multi-target ability apply the same damage effect through target-set resolution.
- [ ] Healing and resource change resolve through generic effects.
- [ ] Adding a new data-defined damaging or healing Ability requires no resolver change, proven by adding one
      in a test.
- [ ] The status and forced-movement extension points accept a registered handler without altering the
      Ability or action pipeline.
- [ ] Composite ordered effects apply in declared order.

## Verification
- Tests: data-only ability addition without resolver change, shared damage effect across single and
  multi-target abilities, generic healing and resource change, extension-point registration, ordered
  composite application, and trace content.

## Invariants to preserve
- Exact damage formulas, status catalogues, and forced-movement rules remain provisional.
- Representative pre-alpha effects are not a closed catalogue.
