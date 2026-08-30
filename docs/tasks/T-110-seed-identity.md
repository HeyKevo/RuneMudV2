# T-110 — Seed and reproducible generation identity

- **Phase:** 10 — Seals
- **Depends on:** T-109B
- **Architecture contracts:** RM-ARC-018, RM-ARC-020
- **Requirements:** PA-SEAL-007, PA-CORE-005

## Goal
Give every generated Seal a reproducible identity, so the same inputs recreate the same Map.

## Scope
- Define the canonical generation identity: a generation version, a seed, and the relevant generation inputs,
  including the exact resource set committed by the Seal creation transaction (RM-ARC-018).
- Guarantee that the same canonical identity regenerates a structurally identical Map, compared through the
  structural identity comparison from T-109B.
- Guarantee that changing any relevant input changes the canonical generation identity.
- Version the identity so future generation changes are detectable rather than silently producing a different Map from the same seed.
- Keep the model compatible with future deterministic sharing without building a marketplace.

## Out of scope
- Online Seal Scroll sharing, which is explicitly not required.

## Acceptance criteria
- [ ] Changing a relevant input changes the canonical generation identity.
- [ ] The same canonical identity recreates the same result, verified structurally.
- [ ] A controlled fixture proves that a changed input can affect the output.
- [ ] No test asserts that every changed input must produce a different Map.
- [ ] The identity carries a generation version, so a generation change is detectable rather than silently
      producing a different Map from the same seed.
- [ ] Nothing in the model blocks future deterministic recreation elsewhere.

## Verification
- Tests: identity changes on relevant input change, structural equality on regeneration from the same
  identity, a controlled fixture demonstrating input influence on output, version presence, and a check that
  no assertion requires a universal one-input-one-different-map relationship.

## Invariants to preserve
- Preserve compatibility with deterministic seed-based recreation where practical.
- Determinism does not require every distinct input combination to produce a distinct Map (RM-ARC-020).
