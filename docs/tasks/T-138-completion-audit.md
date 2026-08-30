# T-138 — Pre-alpha completion audit

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-137B
- **Architecture contracts:** RM-ARC-001 through RM-ARC-020 (all)
- **Requirements:** All `PA-*` requirements; specification sections 21 and 22

## Goal
Independently confirm the pre-alpha meets its completion standard, that every architecture contract is
genuinely satisfied rather than asserted, and that no deferred decision has been silently frozen.

## Scope
- Run `/spec-compliance-review` against the whole implementation.
- Verify each of the ten points of the specification's Pre-Alpha Completion Standard.
- Verify every `RM-ARC-*` contract in `tasks/ARCHITECTURE-CONTRACTS.md`, each with named evidence.
- Enumerate and verify the fourteen revised acceptance scenarios, T-126 through T-137B, including Scenario M
  and Scenario N.
- Audit the deferred-decision list in specification section 21 and confirm each remains replaceable rather
  than embedded across unrelated systems.
- Confirm that adding a new Rune, ability, Item, Node, enemy, Tile template, or Biome requires no change to
  the meaning of Tile, action, combat encounter, Rune, Weave, Rune Set, or Automation Runtime, by actually
  adding one of each as a test.
- Confirm no shipping behavior is satisfied only by a labeled test fixture from T-058A or another fixture.
- Run the full automated suite and the applicable build and static checks.
- Record exactly what was run, what passed, what failed, and what remains deferred.

## Required contract evidence

Each item below needs a named test, client demonstration, structural check, or clearly documented manual
verification. An item that is only asserted is a failure of this audit.

1. Atomic initial Tile observation (RM-ARC-002).
2. Coalesced decision boundaries (RM-ARC-004).
3. Soft-failure fallthrough without starvation (RM-ARC-005).
4. Perception refresh after movement, reveal, target loss, and respawn (RM-ARC-003).
5. One authoritative simulation clock (RM-ARC-001).
6. Action commit, cancellation, and charge semantics (RM-ARC-006).
7. Active-action control-claim manual takeover (RM-ARC-007).
8. Global exploration Entity blocking (RM-ARC-016).
9. Current-actor and Reaction authority rejection tests (RM-ARC-010).
10. Data-defined generic Ability effects (RM-ARC-011).
11. Stable authored IDs with reference-safe rename and blocked deletion (RM-ARC-009).
12. Manual versus Automatic Reaction policy (RM-ARC-013).
13. Frozen combat snapshot through stop and restart (RM-ARC-014).
14. Hard route failure versus soft task navigation failure (RM-ARC-008).
15. Visible exit versus unknown destination behavior (RM-ARC-015).
16. Transactional Seal resource consumption and rollback (RM-ARC-018).
17. Human turns not ended by no-progress protection (RM-ARC-019).
18. Correct determinism assertions (RM-ARC-020).
19. Player-facing inventory, equipment, Rune collection, and save/load flows.
20. Long-run automation soak result (T-125A), with real measured figures.
21. Gambit-style usability result from T-102A, or its explicit unverified status.

Also confirm the generic non-player turn driver (RM-ARC-012) and the special-transition extension point
(RM-ARC-017) are implemented and exercised.

## Acceptance criteria
- [ ] All ten completion-standard points are demonstrated, each with named evidence.
- [ ] All twenty-one evidence items above are demonstrated, each with named evidence.
- [ ] Every `RM-ARC-*` contract, including RM-ARC-012 and RM-ARC-017, is verified and its evidence named.
- [ ] All fourteen acceptance scenarios T-126 through T-137B are run and their real results recorded.
- [ ] Every section 21 deferred decision is confirmed replaceable.
- [ ] A new content item of each listed category is added without altering foundational meanings.
- [ ] No shipping behavior is satisfied only through a labeled test fixture.
- [ ] The full test suite and build checks are run and their real results recorded.
- [ ] Remaining gaps and deferred behavior are reported explicitly, not implied complete.
- [ ] The audit fails if any contract is merely asserted without evidence.

## Verification
- Full automated suite, build and static checks, the fourteen acceptance scenarios, the twenty-one evidence
  items, and the extensibility additions. Report the actual outcome of each; do not claim any check that was
  not run. Where T-102A recorded the usability requirement as unverified, carry that status forward as
  unverified rather than resolving it by assertion.

## Invariants to preserve
- A task is not complete merely because it compiles or launches.
- The audit must fail if a contract is asserted without a test, client demonstration, structural check, or
  clearly documented manual verification appropriate to that contract.
