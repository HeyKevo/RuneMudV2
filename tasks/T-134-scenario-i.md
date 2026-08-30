# T-134 — Scenario I: Rune validation

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-133, T-078, T-100, T-072A
- **Architecture contracts:** RM-ARC-009
- **Requirements:** PA-VALID-002, PA-VALID-003, PA-EXEC-027, PA-UX-007

## Goal
Prove authoring-time validation blocks genuine structural errors while permitting legitimate uncertainty about the world.

## Scope
Execute and verify the scenario end to end:

1. Attempt to add an unowned ability Rune.
2. Attempt an incompatible graph connection.
3. Create a recursive Routine chain.
4. Create a structurally valid North movement step for a future unknown Tile.

Verify the first three are blocked or invalidated with specific reasons, and the uncertain North step is
allowed and handled at runtime. Then verify stable-reference behavior:

1. Rename a called Routine; the caller remains valid and still resolves.
2. Duplicate it; the duplicate receives entirely new IDs.
3. Attempt to delete the referenced original; deletion is blocked and every referrer is listed.

Add an automated integration test, including an indirect recursion chain.

## Acceptance criteria
- [ ] The unowned Rune is blocked with a specific reason.
- [ ] The incompatible connection cannot be created and the reason is shown.
- [ ] Both direct and indirect recursion are rejected, naming the chain.
- [ ] The unexplored-North route step saves and resolves at runtime.
- [ ] Renaming a called Routine leaves its caller valid.
- [ ] Duplicating a Routine mints new IDs and shares no references with the original.
- [ ] Deleting the referenced original is blocked, and the referrer list is shown.

## Verification
- Automated integration test plus a client run through the editor. Record the exact result of each.

## Pass condition
The first three are blocked or invalidated with specific reasons; the uncertain North step is allowed and handled at runtime.
