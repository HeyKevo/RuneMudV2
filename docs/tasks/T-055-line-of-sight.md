# T-055 — Line of sight

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-053, T-019A
- **Architecture contracts:** RM-ARC-003, RM-ARC-010
- **Requirements:** PA-COMBAT-021, PA-KNOW-002

## Goal
Integrate the reusable line-of-sight query from T-019A with combat actions, previews, and combat visibility.
The base spatial query is not owned here: it already exists, because perception depends on it.

## Scope
- Consume the T-019A query; do not reimplement it.
- Let action definitions declare whether they require line of sight, and enforce it in availability checking.
- Provide the line-of-sight validity signal the combat target preview in T-061B displays.
- Trigger a perception refresh when a combat action changes obstruction or visibility, so Known State does
  not retain a target that is no longer visible (RM-ARC-003).
- Verify the policy seam remains replaceable: swapping the line-of-sight policy must not require changes at
  any combat call site.

## Out of scope
- The base spatial query itself (T-019A).
- Cover, concealment degrees, and partial obstruction rules, which are deferred.

## Acceptance criteria
- [ ] Combat uses the T-019A query, with no second line-of-sight implementation.
- [ ] An action declaring a line-of-sight requirement is Unavailable against an obstructed target, with a reason.
- [ ] The availability check and the preview report the same validity for the same state.
- [ ] A combat action that breaks or restores line of sight triggers a perception refresh.
- [ ] A target that loses visibility is removed from Known State rather than remaining targetable.
- [ ] Replacing the line-of-sight policy requires no change at any combat call site.

## Verification
- Tests: absence of a duplicate query implementation, action unavailability with reason, preview and
  availability agreement, perception refresh on a visibility-changing combat action, stale-target removal,
  and policy replacement without call-site changes.

## Invariants to preserve
- Line-of-sight rules must remain an extensible boundary, not a frozen formula.
