# T-030 — Gather action

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-024, T-023, T-026
- **Requirements:** PA-GATHER-002, PA-GATHER-003, PA-ITEM-003, PA-SKILL-004

## Goal
Implement gathering as one shared action that works identically when chosen manually or by a Rune, including the No Pickaxe failure case.

## Scope
- Implement the Gather/Mine action: validate Node availability, interaction range, and the equipment prerequisite; then produce output Items and Skill progress on success.
- Return Failed with reason No Pickaxe when the tool prerequisite is unmet, consuming no Node output and leaving the Node unchanged.
- Return an appropriate failure when the Node is depleted or out of range.
- Emit trace entries and a displayable message for every outcome.

## Out of scope
- Choosing which Node to gather (selectors, T-069).
- Node content definitions (T-117).

## Acceptance criteria
- [ ] Gathering with the required tool succeeds, yields output, depletes the Node, and grants Skill progress.
- [ ] Gathering without the tool returns Failed: No Pickaxe, changes nothing, and does not stop automation.
- [ ] Gathering a depleted or out-of-range Node fails with its own distinct reason.
- [ ] Manual and automated gathering produce identical prerequisites and outputs.

## Verification
- Tests: success path, No Pickaxe path with unchanged Node, depleted and out-of-range paths, manual/automation parity.

## Invariants to preserve
- Ordinary task failures are soft and must not stop the Automation Runtime.
