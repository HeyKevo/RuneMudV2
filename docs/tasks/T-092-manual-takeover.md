# T-092 — Manual takeover and nonconflicting manual input

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-091A, T-033, T-027B, T-047B
- **Architecture contracts:** RM-ARC-007, RM-ARC-014, RM-ARC-022, RM-ARC-025
- **Requirements:** PA-CTRL-008, PA-CTRL-009, PA-CTRL-007, PA-CORE-003

## Goal
Distinguish assisted manual input from full takeover using active action claims and turn legality.

## Scope
- Compare a **legal** manual command's claims with the active/pending automated action's claims.
- On conflict, request full Stop: block new automatic actions, interrupt uncommitted work, let committed atomic work finish with its real result, discard automation activation state, then execute the manual command when legal.
- On no conflict, execute the manual command and leave unrelated automation active.
- During the Character's combat turn, a conflicting manual combat command hands the remaining legal AP/Movement Allowance to the player after any committed action finishes.
- During another actor's turn, accept ordinary manual combat input into T-047B without executing it. At Character turn start, revalidate before stopping automation; a legal conflicting pending intent takes priority over automatic ordinary-action selection, stops the runtime at the shared boundary, and executes. An invalid intent clears with reason and does not force takeover.
- Keep Stop Automation available on every turn.
- During combat, stopping does not mutate the snapshot or activate queued future changes.
- Trace conflicts, nonconflicts, authority rejection, and Player Override.

## Out of scope
- Restart/route return behavior (T-079/T-086).
- Snapshot implementation (T-091).
- Live edit application (T-091A).

## Acceptance criteria
- [ ] Manual movement with no active automated Movement claim is nonconflicting and leaves Reflexes active.
- [ ] Manual movement during automated task navigation conflicts and stops the runtime.
- [ ] A legal manual combat action conflicting with Combat Action ownership stops automation and preserves remaining turn resources.
- [ ] A nonconflicting inventory action leaves automation active.
- [ ] Uncommitted work consumes nothing; committed work finishes with its real result before takeover.
- [ ] Out-of-turn ordinary manual input is accepted as one pending intent, executes only when legal, and cannot be preempted by automatic ordinary-action selection at turn start.
- [ ] An invalid pending intent clears without cost or unnecessary takeover; replacement/cancellation work.
- [ ] Combat stop leaves snapshot/queued edits unchanged.
- [ ] Every case is traced distinctly.

## Verification
- Tests: all claim cases, both commit states, turn-resource handoff, pending-intent priority/revalidation/replacement/cancel, invalid-intent no-takeover, snapshot preservation, and trace reasons.

## Invariants to preserve
- “Player can control at any time” means commands are accepted and Stop is always available; ordinary turn-based actions still execute only with legal authority.
