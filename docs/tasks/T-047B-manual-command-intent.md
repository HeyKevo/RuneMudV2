# T-047B — Deferred manual combat command intent

- **Phase:** 5 — Turn-based combat
- **Depends on:** T-047A, T-033
- **Architecture contracts:** RM-ARC-007, RM-ARC-010, RM-ARC-025
- **Requirements:** PA-CTRL-001, PA-CTRL-002, PA-CTRL-008, PA-COMBAT-017, PA-COMBAT-026

## Goal
Accept a player's ordinary combat command while another Entity owns the turn without executing it illegally or losing the player's intent.

## Scope
- Implement one transient pending manual combat-command slot per player-controlled Character.
- Accept an out-of-turn command as intent only; do not construct/submit the gameplay `ActionRequest` until the Character owns the turn.
- Store action definition, parameters, and player-known target context; reserve no AP, Movement Allowance, resource, Item, or Rune charge.
- Let a new command replace the previous pending command with visible state, and let the player cancel it.
- At Character turn start, before automated ordinary-action selection, revalidate current authority, Known State, target, range, LOS, prerequisites, and costs.
- If legal, execute through the normal manual action path. If automation would claim the same control, hand the intent to T-092 for full takeover before execution.
- If invalid, clear it with the shared typed reason, consume nothing, and leave the turn open.
- Clear it on combat conclusion or Character defeat. Never serialize it.
- Keep Reactions outside this queue.
- Continue rejecting a directly submitted out-of-turn `ActionRequest`; only the player command layer may defer intent.

## Out of scope
- Manual/automatic Reaction ownership (T-059A).
- Rendering queued-command state (T-061B).
- Active-automation conflict handling (T-092).

## Acceptance criteria
- [ ] An out-of-turn manual ordinary command is accepted as one pending intent and does not execute early.
- [ ] No turn resource or gameplay cost is reserved or consumed while pending.
- [ ] A later command replaces the prior one visibly, and Cancel clears it.
- [ ] At Character turn start a legal intent executes through the shared action path before automatic ordinary-action selection.
- [ ] An invalidated target/prerequisite clears with a specific reason, consumes nothing, and leaves the turn open.
- [ ] Combat conclusion/defeat clears the intent and save serialization excludes it.
- [ ] A direct out-of-turn ActionRequest remains rejected by Turn Authority.
- [ ] Reaction opportunities never enter this queue.

## Verification
- Tests: accept-without-execute, no reservation, replace, cancel, legal turn-start execution, target loss, insufficient resource, combat conclusion, defeat, serialization exclusion, direct authority rejection, and Reaction isolation.

## Invariants to preserve
- Command acceptance is not authority bypass.
- At most one ordinary manual combat intent is pending.
