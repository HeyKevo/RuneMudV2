# T-028 — Action registry and capability declaration

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027A, T-027B
- **Architecture contracts:** RM-ARC-005, RM-ARC-006, RM-ARC-007
- **Requirements:** PA-CORE-006, PA-COMBAT-015, PA-EXEC-012

## Goal
Make actions data-driven content that declares target requirements, prerequisites, costs, and result policy without hard-coded pipeline branches.

## Scope
- Define an action definition declaring required target kind or none, range, equipment and Skill prerequisites, resources/AP costs, legal contexts, control claims, effects, and result reasons.
- Register action definitions through the content registry.
- Let the shared lifecycle consume those declarations.
- Expose two pure queries:
  - addressability/selectability, including required target context;
  - preflight preview, including predicted runtime failures such as missing tools or resources.
- Do not treat a predicted soft/hard gameplay failure as a reason for automation to silently skip a submitted, otherwise eligible rule.

## Out of scope
- The control-claim type and stop coordinator themselves (T-027B); this task only requires definitions to use them.
- Ability content (T-058).
- Rune representation (T-070).

## Acceptance criteria
- [ ] A new action can be added through data without editing the pipeline.
- [ ] Addressability rejects a target-requiring action with no target context.
- [ ] Preflight returns specific reasons without side effects.
- [ ] A caller can distinguish Not Addressable from an addressable request predicted to return Failed or Unavailable.
- [ ] Registration rejects an action definition that omits its control-claim declaration.

## Verification
- Tests: data-only action addition, target-context addressability, predicted prerequisite reasons, no preflight side effects, classification distinction, and missing-claim rejection.

## Invariants to preserve
- UI preview and runtime resolution consume one action definition and one validation implementation.
