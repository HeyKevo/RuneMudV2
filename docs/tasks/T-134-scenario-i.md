# T-134 — Scenario I: Rune validation

- **Phase:** 13 — Acceptance scenarios
- **Depends on:** T-133, T-078, T-100
- **Requirements:** PA-VALID-002, PA-VALID-003, PA-EXEC-027, PA-UX-007

## Goal
Prove authoring-time validation blocks genuine structural errors while permitting legitimate uncertainty about the world.

## Scope
Execute and verify the scenario end to end:

1. Attempt to add an unowned ability Rune.
2. Attempt an incompatible graph connection.
3. Create a recursive Routine chain.
4. Create a structurally valid North movement step for a future unknown Tile.

Verify the first three are blocked or invalidated with specific reasons, and the uncertain North step is allowed and handled at runtime. Add an automated integration test, including an indirect recursion chain.

## Acceptance criteria
- [ ] The unowned Rune is blocked with a specific reason.
- [ ] The incompatible connection cannot be created and the reason is shown.
- [ ] Both direct and indirect recursion are rejected, naming the chain.
- [ ] The unexplored-North route step saves and resolves at runtime.

## Verification
- Automated integration test plus a client run through the editor. Record the exact result of each.

## Pass condition
The first three are blocked or invalidated with specific reasons; the uncertain North step is allowed and handled at runtime.
