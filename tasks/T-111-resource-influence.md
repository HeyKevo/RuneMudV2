# T-111 — Resource influence model

- **Phase:** 10 — Seals
- **Depends on:** T-110, T-022
- **Architecture contracts:** RM-ARC-018, RM-ARC-020
- **Requirements:** PA-SEAL-005, PA-SEAL-006

## Goal
Let a player-provided resource materially influence what is generated, through an open model rather than a hard-coded Wood rule.

## Scope
- Define influence as a mapping from staged resource to generation weighting adjustments over module tags, biome selection, and content spawn tables.
- Implement the representative case: Wood biases generation toward forest-themed Tiles and forest-related content.
- Make the influence observable in the generated result, not merely cosmetic.
- Verify influence against a deterministic seed set or a controlled module pool constructed so the influence
  is guaranteed to affect eligibility or weights. Do not require one fixed seed to produce a different Map
  merely because a weight changed (RM-ARC-020).
- Produce a player-readable description of each staged resource's intended direction of influence, without promising exact layouts or counts.
- Keep influence data-driven so new resources and influence categories can be added.

## Out of scope
- The Seal creation UI (T-114).

## Acceptance criteria
- [ ] Staging Wood measurably shifts generated content toward forest themes versus an unstaged baseline, over
      a deterministic seed set or a controlled fixture.
- [ ] No influence test asserts that a single fixed seed must change because a weight changed.
- [ ] A second influence category can be added through data alone.
- [ ] Each staged resource yields a readable predicted-influence description.
- [ ] Influence affects real generation weighting, not just presentation.

## Verification
- Tests: statistical comparison of influenced versus baseline generation across a deterministic seed set, a
  controlled-fixture case where the influence provably changes eligibility, data-only addition of a second
  influence, and description generation.

## Invariants to preserve
- The representative Wood-to-forest influence must not become the only supported category.
- Statistical influence tests use a seed set or controlled fixture, never a single fixed seed.
