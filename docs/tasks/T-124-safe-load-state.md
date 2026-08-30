# T-124 — Safe load state and combat save boundary

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-123, T-079
- **Requirements:** PA-SAVE-003, PA-SAVE-004, PA-EXEC-023, PA-CTRL-006

## Goal
Guarantee that loading always produces a safe, manually controlled state, with automation off and no resumed runtime.

## Scope
- Load with automation Off while preserving the selected Rune Set, so the player chooses when to start.
- Never restore a running Automation Runtime, active Focus progress, call position, or instruction pointer.
- Restrict saving to outside combat or at a safe combat boundary; mid-action and mid-Reaction resume is not required.
- Ensure that starting automation after load builds a fresh runtime and rescans current Known State.

## Out of scope
- Mid-combat save and resume, which is explicitly not required.

## Acceptance criteria
- [ ] Automation is Off after every load, with the selected Rune Set preserved.
- [ ] No transient runtime state is restored under any circumstance.
- [ ] Saving during an unresolved combat action is prevented or deferred to a safe boundary.
- [ ] Starting automation after load produces a fresh runtime.

## Verification
- Tests: automation off after load, selected set preserved, no runtime restoration, save-boundary enforcement, and fresh start after load.

## Invariants to preserve
- A transient Automation Runtime or instruction pointer is never restored as running execution.
