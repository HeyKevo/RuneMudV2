# T-027B — Action control claims and stop coordination

- **Phase:** 3 — Shared action layer
- **Depends on:** T-027A
- **Architecture contracts:** RM-ARC-007
- **Requirements:** PA-CTRL-004, PA-CTRL-008, PA-CTRL-009, PA-EXEC-023

## Goal
Expose what an automated action currently controls and provide one safe stop boundary, so manual takeover is decided from actual runtime ownership rather than configured Weave categories.

## Scope
- Define an extensible action-control claim model including at minimum Movement, Interaction, Combat Action, Target Selection, Reaction, and Inventory/Equipment.
- Require every action definition to declare its claims and reject registration when they are omitted.
- Expose active and pending automated action claims through a read-only runtime query.
- Implement the shared stop coordinator states `Active`, `Stopping`, and `Off`.
- On a stop request, block selection of any new automated action immediately, cancel an uncommitted action with no consumed costs, allow a committed atomic action to finish, then discard transient automation activation state.
- Emit machine-readable stop reasons including Player Override, Player Stop, Movement Stop, and Character Defeat.
- Trace claim acquisition/release and every stop-state transition.

## Out of scope
- Determining whether a particular manual command conflicts (T-092).
- The Automation Runtime itself (T-079).
- Player-facing Start/Stop presentation (T-103).

## Acceptance criteria
- [ ] Every registered action exposes one or more control claims or explicitly declares that it claims none.
- [ ] Active and pending automated claims are queryable without exposing mutable runtime internals.
- [ ] A stop request immediately prevents a new automatic action from beginning.
- [ ] An uncommitted action is interrupted with no consumed costs.
- [ ] A committed atomic action returns its real result, then the runtime reaches Off before another automatic action begins.
- [ ] Stop reasons and claim transitions are traced.

## Verification
- Tests: incomplete action-definition rejection, claim query, stop during pending action, stop during committed action, no post-request automatic selection, final Off state, and trace content.

## Invariants to preserve
- “Immediate Stop” means no new automatic action begins after the request; committed atomic effects are never rolled back.
- Conflict is determined from active action claims, never from Weave category names.
