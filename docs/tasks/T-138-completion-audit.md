# T-138 — Pre-alpha completion audit

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-137B
- **Architecture contracts:** RM-ARC-001 through RM-ARC-025 (all)
- **Requirements:** All `PA-*` requirements; specification sections 21 and 22

## Goal
Independently confirm the pre-alpha meets its completion standard, every architecture contract is evidenced rather than asserted, and deferred product decisions remain replaceable.

## Scope
- Run `/spec-compliance-review` against the whole implementation.
- Verify each of the ten points in the specification's Pre-Alpha Completion Standard.
- Verify every `RM-ARC-*` contract in `tasks/ARCHITECTURE-CONTRACTS.md` with named evidence.
- Run and record the fourteen acceptance scenarios T-126 through T-137B.
- Audit specification section 21 and confirm each deferred decision remains isolated behind a replaceable seam.
- Prove extensibility by adding one temporary test definition of each listed category—Rune, Ability, Item, Node, enemy, Tile template, and Biome—without changing foundational meanings or adding identity-specific resolver branches. Remove or clearly mark the temporary definitions afterward.
- Confirm no shipping behavior is satisfied only by a labeled fixture from T-058A or another test fixture.
- Run the full automated suite, build, architecture checks, and applicable static checks.
- Record exact commands, evidence locations, pass/fail/unverified status, and remaining deferred work.

## Required contract evidence

Each item needs a named automated test, client demonstration, structural check, or explicitly documented manual verification. Assertion alone fails the audit.

1. One authoritative simulation clock, deterministic advancement, pause behavior, and durable timer representation (RM-ARC-001).
2. Atomic initial Tile observation containing all perceived objects before evaluation (RM-ARC-002).
3. Perception and Character self-state refresh after movement, reveal, target loss, respawn, health/resource, inventory/equipment, Skill/status, and ability/Rune availability changes (RM-ARC-003).
4. Coalesced decision boundaries and no boundary reset from a no-state-change Return (RM-ARC-004).
5. Observable soft-failure attempt, same-cycle suppression, lower-priority fallthrough, and no starvation (RM-ARC-005).
6. Action addressability, preflight, Commit, exactly-once cost/charge use, cancellation, and truthful post-Commit outcome semantics (RM-ARC-006).
7. Active-action control claims, Stopping boundary, conflicting takeover, and nonconflicting assisted input (RM-ARC-007).
8. Hard route failure versus soft task-navigation failure (RM-ARC-008).
9. Stable authored IDs, rename safety, deep duplication, reference resolution, and blocked deletion (RM-ARC-009).
10. Current-actor authority and Reaction-token authority against manual, non-player, and automation callers (RM-ARC-010).
11. Data-defined generic Ability effects and absence of Ability-ID resolver branches (RM-ARC-011).
12. Generic deterministic non-player turns using the shared legal-choice/action path (RM-ARC-012).
13. Manual/Automatic Reaction defaults, mutual exclusion, stop rerouting, and clean decline (RM-ARC-013).
14. Frozen combat configuration through edits, Stop, restart, both snapshot-creation timings, and post-combat activation (RM-ARC-014).
15. Visible exit, unknown destination, known destination, and traversed connection remaining distinct in runtime, map UI, and persistence (RM-ARC-015).
16. Exploration and combat Entity blocking through one shared occupancy model (RM-ARC-016).
17. A special transition such as the Seal return portal without fabricating a cardinal exit (RM-ARC-017).
18. Transactional Seal reservation, cancellation, exactly-once consumption, rollback, and retry (RM-ARC-018).
19. Human turns and Manual Reaction decisions surviving no-progress watchdog duration (RM-ARC-019).
20. Correct generation determinism assertions and controlled influence proof without universal different-input/different-map claims (RM-ARC-020).
21. Normal Routine result return, branch routing, discarded interrupted frames, fresh Reflex Return, and transient route logical state (RM-ARC-021).
22. Safe live exploration edit restart, unrelated/rename-only edit behavior, and combat queue status (RM-ARC-022).
23. Out-of-combat-only save boundary and structural exclusion of encounter/runtime/pending-command state (RM-ARC-023).
24. Tile graph/scene-space independence with reciprocal sockets and no global packing requirement (RM-ARC-024).
25. Out-of-turn manual command acceptance as one transient intent, no reservation, replacement/cancellation, turn-start revalidation, authority preservation, and priority over automatic ordinary-action selection (RM-ARC-025).
26. Player-facing inventory, equipment, Character/Skill, Rune collection/charges, target selection, automation Start/Stop, and save/load flows.
27. Long-run automation soak result from T-125A with actual measured figures and bounded resource/subscription behavior.
28. Gambit-style usability result from T-102A, or an explicit `Unverified - Independent Tester Unavailable` record with the pending procedure preserved.

## Acceptance criteria
- [ ] All ten completion-standard points are demonstrated with named evidence.
- [ ] All twenty-eight evidence items above have an honest Pass, Fail, or permitted Unverified status and named evidence/reason.
- [ ] Every RM-ARC-001 through RM-ARC-025 contract is verified; none is accepted by assertion.
- [ ] All fourteen scenarios T-126 through T-137B are run and their actual results recorded.
- [ ] Every section 21 deferred decision is confirmed replaceable rather than embedded across unrelated systems.
- [ ] The temporary extensibility additions require no foundational semantic or identity-specific resolver changes.
- [ ] No shipping behavior passes only through a labeled test fixture.
- [ ] The full test suite, build, architecture checks, and applicable static checks are run and recorded.
- [ ] Remaining failures, gaps, and unverified external validation are reported explicitly.
- [ ] The audit fails if any required contract is only asserted without appropriate evidence.

## Verification
Run the full suite, build/static/architecture checks, fourteen acceptance scenarios, twenty-eight evidence checks, and temporary extensibility additions. Produce a completion report with exact commands and artifact/test references. Carry an honest T-102A Unverified status forward; do not turn it into Passed by assertion.

## Invariants to preserve
- Compilation or launch alone never proves completion.
- Product-deferred behavior must remain visibly deferred.
- The automated concept-art workflow is outside this package and outside this audit.
