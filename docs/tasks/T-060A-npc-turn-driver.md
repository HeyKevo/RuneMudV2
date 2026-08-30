# T-060A — Non-player combat turn driver

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-060, T-058A, T-047A
- **Architecture contracts:** RM-ARC-012
- **Requirements:** PA-COMBAT-017, PA-COMBAT-026, PA-COMBAT-012, PA-CORE-005

## Goal
Let non-player combatants actually take and end their turns, through the same action layer as everything
else, before any manual encounter is claimed complete.

## Scope
- Implement one generic controller that acts only when its Entity owns the current turn, validated through
  T-047A authority.
- Request the same legal-choice set manual control and Rune automation receive.
- Choose behavior deterministically from the data-driven priorities on the Entity's behavior profile.
- Move, act, or End Turn exclusively through the shared action layer.
- Terminate the turn reliably when no useful legal action remains, including under no-progress protection.
- Never branch on a specific enemy definition ID.
- Trace each non-player decision with the profile rule, values, action, and result.

## Out of scope
- Character combat automation (T-089), which is the player's Rune runtime.
- Representative enemy content (T-116), which supplies data only.
- Advanced enemy AI and final behavior design.

## Acceptance criteria
- [ ] A non-player combatant takes a legal turn and ends it, without stalling the encounter.
- [ ] The driver acts only on its own turn and is rejected otherwise by turn authority.
- [ ] The legal-choice set matches what manual control receives for the same state.
- [ ] The same state and seed produce the same non-player decision every run.
- [ ] No code path branches on a specific enemy definition ID.
- [ ] A profile with no applicable priority ends the turn rather than freezing.

## Verification
- Tests: full non-player turn on the T-058A layout, out-of-turn rejection, choice-set parity with manual,
  determinism across repeated runs, absence of definition-ID branches, and clean turn end with no
  applicable priority.

## Invariants to preserve
- Enemies are content instances, not hard-coded special cases.
- Manual, AI, and automated turns use the same legal action evaluation.
