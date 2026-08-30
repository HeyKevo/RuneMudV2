# T-078 — Structural validation and warnings

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-077, T-075, T-064, T-066
- **Requirements:** PA-VALID-001, PA-VALID-002, PA-VALID-003, PA-VALID-004

## Goal
Validate Weaves and Rune Sets using only what the player can legitimately attest at authoring time, distinguishing hard structural errors from soft warnings.

## Scope
- Reject or block activation for: missing required Rune inputs, incompatible connection types, missing required selector configuration or target-context port, missing referenced Routine or Focus, direct or indirect recursion, exceeded active capacity, use of an unowned or unlocked Rune, and a Weave with no entry point. This validates authored structure; it must not require a matching world target to exist now.
- Allow uncertain future world assumptions, such as a route step requesting North into an unexplored Tile.
- Emit warnings, not errors, for conditions such as a currently unusable Skill, a missing tool, or zero charges, while preserving the saved Weave.
- Return structured results with a specific reason and the offending element so the editor can point at it.

## Out of scope
- Editor presentation of results (T-100).
- Runtime failures, which are a separate category.

## Acceptance criteria
- [ ] All eight listed structural errors are detected with specific reasons.
- [ ] A route step into an unexplored direction validates successfully.
- [ ] A correctly configured target selector validates even when no current world object matches it.
- [ ] Zero charges and a missing tool produce warnings, and the Weave stays saved.
- [ ] Results identify the offending element.

## Verification
- Tests: one case per structural error, the uncertain-North case passing, a configured selector with zero current matches passing, and warning-versus-error classification.

## Invariants to preserve
- Authoring-time validity is distinct from runtime availability, and validation must not use omniscient world knowledge.
