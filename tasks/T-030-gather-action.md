# T-030 — Gather action

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-024, T-023, T-026
- **Architecture contracts:** RM-ARC-005, RM-ARC-006
- **Requirements:** PA-GATHER-002, PA-GATHER-003, PA-ITEM-003, PA-SKILL-004, PA-EXEC-016

## Goal
Implement gathering once for manual and automated use, including an observable soft No Pickaxe result.

## Scope
- Implement Gather/Mine: validate target context, Node availability, range, and equipment prerequisite; produce Items, depletion, and Skill progress on success.
- Treat a known target with no Pickaxe as addressable but preflight-blocked. A submitted request returns `Failed: No Pickaxe`, changes nothing, and remains a soft result.
- Return distinct soft results for depleted, out-of-range, target lost, and target unreachable cases.
- Use the shared lifecycle for Commit and atomic world changes.
- Emit trace and displayable feedback for every result.

## Out of scope
- Selecting the Node (T-069/T-082).
- Node content definitions (T-117).

## Acceptance criteria
- [ ] Gathering with the required tool yields output, depletes the Node, and grants Skill progress atomically.
- [ ] Gathering without the tool is attempted, returns Failed: No Pickaxe, changes nothing, and permits rule fallthrough.
- [ ] The preflight UI can predict No Pickaxe without consuming anything.
- [ ] Depleted, out-of-range, target-lost, and unreachable cases have distinct results.
- [ ] Manual and automated gathering are identical.

## Verification
- Tests: success transaction, No Pickaxe attempt and fallthrough, preflight prediction, all distinct failure paths, unchanged Node on failure, and caller parity.

## Invariants to preserve
- Ordinary task failure is observable and soft.
