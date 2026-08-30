# T-072 — Canonical Weave representation

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-071, T-064
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-EXEC-001, PA-EXEC-002, PA-UX-006, PA-WEAVE-001

## Goal
Define the one canonical behavior model that both the simple ordered rule UI and the advanced graph UI represent. There must never be two scripting engines.

## Scope
- Define the Weave as a graph of Rune instances with typed connections, exactly one entry point, deterministic evaluation order, result branches, calls, and exits.
- Represent a simple ordered rule as a specific, recognizable shape within this same graph, so it can round-trip to and from the rule view.
- Support create, name, edit, duplicate, save, enable, disable, and delete on saved Weaves.
- Keep the saved definition entirely separate from transient runtime execution state.

## Out of scope
- Stable identity, reference integrity, and deletion blocking (T-072A).
- The rule editor (T-093, T-093A) and graph editor (T-098, T-098A, T-098B).
- Runtime evaluation (T-079 onward).

## Acceptance criteria
- [ ] A Weave has exactly one entry point and a deterministic, inspectable evaluation order.
- [ ] A simple ordered rule and its graph form are the same underlying object.
- [ ] The saved definition contains no runtime execution state.
- [ ] Full lifecycle operations are supported on saved Weaves.

## Verification
- Tests: single-entry enforcement, deterministic ordering, rule-to-graph identity, absence of runtime state in the saved model, and lifecycle operations.

## Invariants to preserve
- The Gambit-like rule builder and the graph editor are one behavior model, not independent scripting engines.
