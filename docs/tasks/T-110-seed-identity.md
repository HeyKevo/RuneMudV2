# T-110 — Seed and reproducible generation identity

- **Phase:** 10 — Seals
- **Depends on:** T-109
- **Requirements:** PA-SEAL-007, PA-CORE-005

## Goal
Give every generated Seal a reproducible identity, so the same inputs recreate the same Map.

## Scope
- Define the generation identity: a seed plus the relevant generation inputs, including staged resource influence.
- Guarantee the same identity and inputs regenerate an identical Map.
- Version the identity so future generation changes are detectable rather than silently producing a different Map from the same seed.
- Keep the model compatible with future deterministic sharing without building a marketplace.

## Out of scope
- Online Seal Scroll sharing, which is explicitly not required.

## Acceptance criteria
- [ ] The same identity and inputs produce an identical Map, verified structurally.
- [ ] Changing any relevant input changes the result.
- [ ] The identity carries a generation version.
- [ ] Nothing in the model blocks future deterministic recreation elsewhere.

## Verification
- Tests: regeneration equality from the same identity, divergence on input change, and version presence.

## Invariants to preserve
- Preserve compatibility with deterministic seed-based recreation where practical.
