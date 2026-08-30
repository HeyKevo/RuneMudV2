# T-005 — Deterministic randomness and seed service

- **Phase:** 0 — Project foundation
- **Depends on:** T-004
- **Requirements:** PA-CORE-005, PA-SEAL-007

## Goal
Provide a single seeded randomness service so simulation and generation are reproducible and ambient global randomness never leaks into gameplay decisions.

## Scope
- Implement a seedable random source with independent named streams (for example generation, combat resolution, loot) so consuming one stream does not shift another.
- Provide deterministic derivation of a child stream from a parent seed plus a stable key.
- Forbid engine-global random APIs in Domain and Automation code through a check or a documented review rule.

## Out of scope
- Choosing final generation, damage, or loot formulas.

## Acceptance criteria
- [ ] The same seed and call sequence produce identical results.
- [ ] Two named streams are independent: drawing from one does not shift the other.
- [ ] Domain and Automation code have no access to unseeded global randomness.

## Verification
- Tests: same-seed equality, stream independence, child-stream determinism.

## Invariants to preserve
- Deterministic decisions given the same Known State, Rune Set, priorities, and available actions.
- Randomness occurs only where a rule, action, or mechanic explicitly calls for it.
