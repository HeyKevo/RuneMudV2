# Rune MUD Microtask Remediation Report

**Applies to:** `docs/tasks/`, revised under `docs/Rune_MUD_Microtask_Remediation_Specification.md`
**Baseline:** `docs/Rune_MUD_Pre-Alpha_Specification.md` (unchanged)
**Scope of work:** task documents only. No game code was implemented, no balance value was chosen, and no
product decision was changed.

## Summary

| Metric | Before | After |
|---|---|---|
| Task files | 138 | 167 |
| Tasks added | — | 29 |
| Tasks changed | — | 79 (78 task files + README) |
| Tasks removed | — | 0 |
| Task IDs preserved | — | 138 of 138 |
| Normative contracts | 0 | 20 (`RM-ARC-001` … `RM-ARC-020`) |
| Dependency edges changed | — | 45 |
| `PA-*` requirements covered | 221 | 221 |
| Acceptance scenarios | 12 (A–L) | 14 (A–N) |

Every existing task ID was preserved. New tasks use alphabetical suffixes and execute between their base
task and the next numeric task.

## 1. Files added

### Normative documents

| File | Purpose |
|---|---|
| `ARCHITECTURE-CONTRACTS.md` | The 20 `RM-ARC-*` runtime contracts, each with its owning and consuming tasks, plus a contract-to-task index. |
| `REMEDIATION-REPORT.md` | This document. |

### New microtasks (29)

| Task | Title | Depends on |
|---|---|---|
| T-005A | Authoritative game clock | T-005 |
| T-019A | Spatial line-of-sight query foundation | T-019, T-010, T-018 |
| T-020A | Perception refresh and atomic Known State commit | T-020, T-005A, T-019A |
| T-027A | Action execution lifecycle and control claims | T-027 |
| T-044A | Inventory and equipment UI | T-041, T-022, T-023, T-032 |
| T-044B | Character and Skill UI | T-044A, T-026 |
| T-044C | Noncombat target selection and inspection | T-043, T-021, T-033 |
| T-047A | Combat turn and Reaction authority | T-047 |
| T-057A | Generic ability effect model | T-057, T-028 |
| T-058A | Combat test-fixture content | T-058, T-019, T-020A |
| T-060A | Non-player combat turn driver | T-060, T-058A, T-047A |
| T-061A | Combat movement and facing preview | T-061, T-050, T-053, T-054 |
| T-061B | Combat action, target, LOS, and Reaction UI | T-061A, T-055, T-056, T-059 |
| T-066A | Rune collection and charge UI | T-066, T-044B |
| T-072A | Stable identity and reference integrity | T-072 |
| T-081A | Decision-cycle fallthrough and soft-failure suppression | T-081, T-020A, T-027A |
| T-089A | Reaction ownership policy | T-089, T-076, T-059 |
| T-093A | Simple rule list interaction and lifecycle | T-093, T-072A |
| T-098A | Graph node and connection editing | T-098 |
| T-098B | Graph and rule synchronization | T-098A, T-094 |
| T-102A | Gambit accessibility verification | T-102, T-097 |
| T-109A | Module placement and socket compatibility | T-109 |
| T-109B | Generated Map validation and deterministic topology tests | T-109A |
| T-114A | Seal influence preview UI | T-114, T-111, T-041 |
| T-114B | Seal creation commit, entry, and rollback | T-114A, T-109B, T-112 |
| T-124A | Player save/load flow | T-124 |
| T-125A | Long-run automation soak | T-125, T-113, T-089, T-107 |
| T-137A | Scenario M: Reaction ownership | T-137, T-089A, T-061B |
| T-137B | Scenario N: combat edit, stop, and restart snapshot | T-137A, T-091, T-092 |

## 2. Tasks split

Each split keeps the base task session-sized and preserves the original `PA-*` coverage across the resulting
files. Downstream dependencies were repointed to the **final** split task, not the base.

| Base task | Retained scope | Split into | Downstream now depends on |
|---|---|---|---|
| T-061 Combat UI | Initiative strip, current actor, AP, Movement Allowance, facing | T-061A, T-061B | T-062 → T-061B |
| T-093 Simple rule builder | One rule row, its data binding, plain-language rendering | T-093A | T-101 → T-093A |
| T-098 Graph view | Canvas rendering, selection, pan, zoom | T-098A, T-098B | T-101 → T-098B |
| T-109 Seal generation | Deterministic connected module topology, pre-placement | T-109A, T-109B | T-110 → T-109B |
| T-114 Seal creation | `SealCreationDraft`, inventory reservation, cancellation | T-114A, T-114B | T-136 → T-114B |

T-138 remains one task because it is verification and reporting, but its scope now explicitly enumerates the
fourteen revised scenarios and all twenty contracts.

## 3. Files changed

79 files were modified: 78 task files plus `README.md`.

- **Phase 0:** T-004, T-007
- **Phase 1:** T-010, T-011, T-014, T-015, T-017
- **Phase 2:** T-018, T-020, T-021, T-024
- **Phase 3:** T-027, T-028, T-029, T-033, T-034
- **Phase 4:** T-042, T-043, T-044
- **Phase 5:** T-046, T-049, T-050, T-051, T-052, T-053, T-055, T-057, T-058, T-059, T-060, T-061, T-062
- **Phase 6:** T-070, T-071
- **Phase 7:** T-072, T-074, T-075, T-076, T-080, T-081, T-082, T-083, T-084, T-085, T-086, T-087, T-088,
  T-089, T-090, T-091, T-092
- **Phase 8:** T-093, T-098, T-101, T-102
- **Phase 9:** T-106
- **Phase 10:** T-109, T-110, T-111, T-113, T-114
- **Phase 11:** T-116
- **Phase 12:** T-120, T-122, T-123, T-125
- **Phase 13:** T-126 – T-138 (all thirteen)

`README.md` was rewritten to add the suffixed-ordering rule, cite `ARCHITECTURE-CONTRACTS.md` as normative,
document the `Architecture contracts` task field, distinguish test fixtures from representative shipping
content, prohibit completing a production-facing task through a fixture, prohibit early final-persistence
claims, update the phase table, and list all 167 tasks in natural order.

## 4. Task dependencies changed

45 dependency edges changed. Grouped by the correction that motivated them:

**Authoritative clock (RM-ARC-001)**
- T-024 → `+T-005A, +T-020A`
- T-113 → `+T-005A, +T-058A`
- T-120 → `+T-005A, +T-072A`

**Line of sight before perception (RM-ARC-002/003)**
- T-020 → `+T-019A`
- T-055 → `T-053, T-019A` (was `T-053, T-010`)

**Atomic Known State commit (RM-ARC-002/004)**
- T-021 → `T-020A` (was `T-020`)
- T-046 → `T-020A` (was `T-020`)
- T-080 → `+T-020A`
- T-116 → `T-020A` (was `T-020`)
- T-128, T-133 → `+T-020A`

**Action lifecycle and claims (RM-ARC-006/007)**
- T-028 → `T-027A` (was `T-027`)
- T-046, T-083, T-085, T-092, T-129, T-135 → `+T-027A`
- T-029 through T-034 inherit T-027A transitively through T-028.

**Turn and Reaction authority (RM-ARC-010)**
- T-049 → `T-047A` (was `T-047`)
- T-051, T-052, T-057, T-059, T-089, T-132 → `+T-047A`
- T-050, T-061, T-062, T-090 inherit it transitively.

**Ability effects (RM-ARC-011)**
- T-058 → `T-057A` (was `T-057`)
- T-059 → `T-057A, T-047A` (was `T-057`)

**Non-player turn driver (RM-ARC-012)**
- T-061 → `T-060A` (was `T-060`)
- T-062 → `T-061B, T-060A, T-033` (was `T-061, T-033`)
- T-116 → `+T-060A`

**Stable identity (RM-ARC-009)**
- T-075, T-076, T-091, T-120, T-134 → `+T-072A`
- T-101 → `T-098B, T-093A, T-072A` (was `T-098, T-093`)

**Decision-cycle fallthrough (RM-ARC-005)**
- T-082 → `T-081A` (was `T-081`)
- T-088 → `T-081A` (was `T-081`)
- T-083, T-084, T-085, T-089, T-131 → `+T-081A`

**Reaction ownership (RM-ARC-013)**
- T-090 → `T-089A` (was `T-089`)
- T-102 → `+T-089A`

**Movement severity (RM-ARC-008)**
- T-087 → `+T-029`

**Exploration occupancy (RM-ARC-016)**
- T-053 → `+T-018`

**Generation and Seal transaction (RM-ARC-018/020)**
- T-110 → `T-109B` (was `T-109`)
- T-136 → `T-114B` (was `T-114`)

**Player-facing flows**
- T-126 → `T-125A, T-062, T-115, T-117, T-044A, T-044C` (was `T-125, T-062, T-115, T-117`)
- T-131 → `+T-044A`
- T-137 → `T-124A` (was `T-124`)
- T-138 → `T-137B` (was `T-137`)

## 5. Issues resolved

| # | Issue in the original package | Resolution | Owning task(s) |
|---|---|---|---|
| 1 | No single time authority; each timed system would create its own engine timer, and a respawn could reinforce an active encounter. | One replaceable simulation clock with deterministic test advancement, durable due-time persistence, and in-combat deferral. | T-005A; T-024, T-113, T-120, T-123, T-125 |
| 2 | Perception published results object-by-object, so automation could decide against a half-scanned Tile and detection order could beat rule priority. | One scan builds a complete immutable versioned snapshot, commits atomically, then publishes one decision boundary. | T-020A; T-020, T-021, T-128, T-133 |
| 3 | No owner for perception refresh; stale targets and invisible respawns were possible. | A single perception service with an explicit refresh-trigger list and a no-stale-target guarantee. | T-020A; T-024, T-055, T-113 |
| 4 | One action producing four state changes would trigger four competing evaluations. | Same-transaction events coalesce into one boundary against one Known State version. | T-020A, T-081A; T-080, T-060 |
| 5 | A soft failure could be reselected immediately, starving every lower-priority rule. | Decision-cycle IDs, attempted-rule tracking, no same-cycle reselection, reset only on real state change. | T-081A; T-081, T-083, T-084, T-131 |
| 6 | No shared commitment model: cost, charge, and interruption semantics could differ per action. | One lifecycle with a side-effect-free availability check and exactly-once commit. | T-027A; T-027, T-046, T-135 |
| 7 | Manual takeover was decided from configured Weave categories, so an auto-navigating Routine holding Movement went undetected. | Conflict is decided from the active or pending action's control claims. | T-027A, T-092; T-033, T-127, T-129 |
| 8 | Every movement failure risked escalating to Movement Stop, including an unreachable Node inside a task Routine. | Explicit movement intent and severity; hard only for route steps, route-start return, and declared must-reach objectives. | T-029, T-087; T-015, T-086, T-130 |
| 9 | Weave references by display name meant a rename broke callers, and a confirmed deletion could dangle. | Immutable IDs for Weave, Rune Set, rule, and Rune instance; referenced deletion blocked with referrers listed. | T-072A; T-071, T-075, T-076, T-101, T-122, T-134 |
| 10 | Nothing prevented a non-current actor from acting, including a directly constructed request. | Encounter-issued turn-authority and reaction-opportunity tokens validated by every caller. | T-047A; T-049–T-052, T-057, T-059, T-089, T-090, T-132 |
| 11 | Abilities risked ability-ID-specific resolver branches. | Data-defined generic effects with a registry; multi-target comes from target-set resolution. | T-057A; T-058, T-116 |
| 12 | No enemy could take a turn, so "manual combat complete" was unachievable, and T-116 implied it would create the driver. | Generic deterministic non-player turn driver plus fixture content; T-116 supplies data only. | T-058A, T-060A; T-062, T-116, T-126, T-132 |
| 13 | Reaction ownership was undefined: manual prompt and automatic selection could both fire or both stall. | Explicit Manual/Automatic ownership mode on the Rune Set, visible in UI and persisted. | T-089A; T-059, T-061B, T-076, T-090, T-102, T-137A |
| 14 | Snapshot behavior across stop and restart during one encounter was unspecified. | Seven-rule snapshot contract covering both creation timings, stop, restart, and post-combat activation. | T-091; T-076, T-092, T-102, T-137B |
| 15 | "Discovered connection" conflated seeing an exit with knowing its destination. | Three separate states: visible exit, destination known, connection traversed. | T-011, T-017; T-042, T-044, T-123, T-137 |
| 16 | Entity blocking was a combat-only feature; the Character could walk through an NPC while exploring. | Shared footprint and dynamic occupancy seam used by exploration and combat alike. | T-010, T-014, T-015, T-018; T-053 |
| 17 | Stairs and portals were treated as visual variants of cardinal exits, and the Seal portal had no home. | Ordinary variants stay cardinal; a separate special-transition extension point carries the rest. | T-011; T-016, T-042, T-052, T-112 |
| 18 | Seal creation was not transactional: a generation failure could consume resources and produce nothing. | Reserve on stage, consume exactly once on commit, full rollback on failure, safe retry. | T-114, T-114B; T-114A, T-136 |
| 19 | No-progress protection could force-end a human turn while the player was thinking. | Protection applies to automated and non-player turns only; no manual-turn timeout in pre-alpha. | T-047A, T-051; T-088, T-061B, T-126, T-137A |
| 20 | T-110 asserted that changing any input must change the Map, which determinism does not provide. | Changing an input changes the canonical identity; a changed result is required only under a controlled fixture. | T-110; T-109B, T-111, T-136 |
| 21 | `Call Routine` appeared in both the Action Rune and flow Rune categories. | Removed from T-070; owned solely by T-071 as a call/flow Rune returning a Routine result. | T-070, T-071 |
| 22 | T-058 re-authored Move and End Turn as Ability content, duplicating T-050 and T-051. | Removed; T-058 may expose metadata but there is one action definition and implementation each. | T-058 |
| 23 | T-074 and T-076 claimed save/load verification before persistence existed. | Replaced with model serialization and DTO round-trip proof; T-122 owns the real proof. | T-074, T-076, T-122 |
| 24 | No player-facing path to equip a Pickaxe, inspect Skills, see Rune charges, select a target, or save; scenarios leaned on debug commands. | Five new UI tasks covering inventory/equipment, character/Skills, target selection, Rune collection, and save/load. | T-044A, T-044B, T-044C, T-066A, T-124A |
| 25 | Gambit accessibility could be declared met purely because rules were technically authorable. | Explicit usability constraints in T-093 plus a tester procedure that must report "unverified" if unrun. | T-093, T-102A, T-138 |
| 26 | T-020 depended on the later combat task for line of sight. | The reusable spatial query moved earlier as its own task. | T-019A, T-020, T-055 |
| 27 | Long-running automation had no validation, so starvation, leaks, and drift were undetectable. | Deterministic soak with measured bounds for starvation, trace growth, subscriptions, stale targets, drift, and memory. | T-125A |
| 28 | Population randomness could reorder Map topology when unrelated content was added. | Topology and population use separate deterministic streams. | T-109 |
| 29 | Phase 5 would have created production enemy content that Phase 11 later replaced. | Labeled, registry-marked test fixtures, explicitly excluded from shipping content. | T-058A; README fixture policy |
| 30 | The completion audit verified `PA-*` only and could pass a contract by assertion. | T-138 enumerates 21 named evidence items and fails if any contract is asserted without evidence. | T-138 |

## 6. Automated task-package validation

A validation pass was written and run over the task Markdown files. All 25 checks pass.

```text
Task files: 167
Contracts:  20
PA-* in spec: 221

PASS  1. Every task ID is unique  (167 files, 167 unique IDs)
PASS  2. Every dependency resolves
PASS  3. No task depends on a later task in natural order
PASS  4. Every PA-* requirement remains covered  (221 spec IDs, 221 covered)
PASS  4b. No task cites a nonexistent PA-* requirement
PASS  5a. Every RM-ARC-* is cited by an implementation task
PASS  5b. Every RM-ARC-* is verified by T-138
PASS  5c. No task cites a nonexistent RM-ARC-*
PASS  7. `Call Routine` is defined in only one Rune category  (owner: T-071)
PASS  7b. T-070 explicitly excludes Call Routine
PASS  8. Move and End Turn are not re-authored as Ability content
PASS  8b. T-058 asserts a single canonical implementation for each
PASS  9. No task stores Weave references by display name
PASS  9b. T-071 references Focus by stable WeaveId
PASS  10. Entity blocking is not defined as combat-only
PASS  11. No task requires every changed generation input to produce a different Map
PASS  11b. T-110 asserts identity change instead
PASS  12. No task before Phase 12 claims final save/load verification
PASS  13a. Every task appears in the README ordered list
PASS  13b. README lists no nonexistent task
PASS  13c. README states the suffixed-ordering rule
PASS  13d. README cites ARCHITECTURE-CONTRACTS.md as normative
PASS  13e. README distinguishes fixtures from shipping content
PASS  14. Every task has Goal, Acceptance criteria, and Verification
PASS  15. Every task except T-001 declares dependencies

25 checks, 0 failed
```

Notes on the two checks the remediation specification lists that are not fully mechanical:

- **"No implementation concern is owned by two conflicting tasks."** The mechanically checkable instances
  are covered by checks 7, 7b, 8, 8b, and 10. The remainder was resolved by review: every split task states
  in its **Out of scope** section which sibling owns the adjacent work, and each base task points forward to
  its splits. No duplicate ownership was found after that pass.
- **"Every `RM-ARC-*` contract is referenced by at least one implementation task and T-138."** Check 5a
  excludes T-138 from the implementation set, so a contract cited only by the audit would fail. It does not.

The validator is reproducible; it reads only the task directory and the baseline specification.

## 7. Deviations from the remediation specification

Two places where the letter of the instruction could not be followed exactly. Both preserve the stated
intent and neither changes product behavior.

**7.1 Entity footprint foundation (Section 5.14).** The instruction was to "move the Entity footprint
foundation to T-018 **or otherwise make it shared with exploration**." T-018 sits in Phase 2, but T-014 and
T-015 sit in Phase 1 and must already respect Entity occupancy, so a direct T-014 → T-018 dependency would
be a forward dependency in natural order.

The second branch was taken. T-010 now owns the shared footprint representation and a registerable dynamic
occupancy seam consulted by one combined blocking query. T-014 and T-015 consume that query and are tested
against a fixture occupancy source. T-018 registers real Entity footprints through the seam and carries the
acceptance criteria that the Character cannot walk through an NPC and that navigation routes around a
blocking Entity. T-053 is narrowed to combat-specific legality, adjacency, and pass-through exceptions.
Entity blocking is therefore genuinely shared, and no forward dependency was introduced.

**7.2 Manual target selection (Section 5.11).** The instruction offered "T-043 or T-044C". T-044C was
chosen and given the whole concern, rather than splitting it across both. T-043 retains interaction feedback
and now provides the feedback surface T-044C uses for selected-target state. T-033 declares the contract and
consumes the selection; T-044C owns the player-facing interaction.

## 8. Unresolved product decisions

None. Every correction in the remediation specification was resolvable from the baseline specification,
the standing project rules, or the least-committal extensible interpretation. No mutually exclusive product
requirements were encountered, and no deferred game-design question was silently settled.

Three points are worth flagging as **pre-alpha technical contracts that remain replaceable**, recorded here
so they are not later mistaken for product decisions:

1. `ConsumeOnSuccessfulCreation` is the pre-alpha Seal resource consumption policy (RM-ARC-018). The policy
   is a replaceable seam; the product owner may change it without restructuring the transaction.
2. Post-commit interruption does not refund costs by default (RM-ARC-006). This is a default, not a final
   rule; an action definition may declare otherwise.
3. Reaction ownership ships with Manual and Automatic modes (RM-ARC-013). The set is deliberately open, and
   the two modes are a minimum rather than a closed taxonomy.

One item is expected to be reported as **not yet satisfied** rather than passed, by design: the Gambit
usability objective in T-102A. If no independent tester is available when that task runs, it must record the
requirement as unverified. T-138 carries that status forward rather than resolving it by assertion.

## 9. Scope statement

No game code was implemented as part of this remediation. No balance value was selected. No `PA-*`
requirement was added, removed, reworded, or reinterpreted, and `docs/Rune_MUD_Pre-Alpha_Specification.md`
was not modified.
