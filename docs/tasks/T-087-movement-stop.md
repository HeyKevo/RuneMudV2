# T-087 — Movement Stop hard failure

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-086, T-079, T-029
- **Architecture contracts:** RM-ARC-008
- **Requirements:** PA-EXEC-021, PA-EXEC-026, PA-EXEC-022, PA-UI-006

## Goal
Implement Movement Stop as the one hard automation failure: it stops the entire runtime and tells the player why.

## Scope
- Enter Movement Stop only when an active Movement behavior cannot perform a required route transition, cannot
  reach its required route start, or cannot reach a movement objective **explicitly marked required or hard**
  by its caller (RM-ARC-008).
- Never escalate a movement failure to Movement Stop because it is a movement failure. Escalation follows the
  request's declared intent and failure severity from T-029.
- Treat navigation inside a task Routine, such as approaching a Node, chest, Item, or selected interaction
  target, as soft by default.
- On Movement Stop: halt the entire Automation Runtime, alert the player with the specific reason, and leave the Character playable manually.
- Keep this strictly distinct from ordinary soft failures such as a missing tool or a depleted Node.
- Trace the Movement Stop event with its reason and context.

## Out of scope
- Non-movement failures, which stay soft (T-083).
- The movement intent and severity classification itself (T-029).

## Acceptance criteria
- [ ] A route step requesting a nonexistent exit enters Movement Stop and stops the runtime.
- [ ] An unreachable route start enters Movement Stop.
- [ ] The player receives a specific visible reason, such as No North Exit.
- [ ] The Character remains manually playable after Movement Stop.
- [ ] A missing tool never triggers Movement Stop.
- [ ] An unreachable Iron Node inside a Mine Target Routine is a soft failure that does not stop the runtime.
- [ ] A temporarily blocked optional target produces a soft failure or a replan, per the action's policy,
      never a hard stop.
- [ ] An unmarked movement objective is never escalated to Movement Stop.

## Verification
- Tests: absent required North route exit producing a hard stop, unreachable route start producing a hard
  stop, unreachable Iron Node inside Mine Target producing a soft failure with the runtime still running,
  temporarily blocked optional target producing a soft failure or replan, runtime halted on genuine hard
  stops, reason surfaced, and manual play still available afterward.

## Invariants to preserve
- Movement Stop is a distinct hard-failure state with a clear player-visible reason.
- Hardness is data and configuration, never inferred from all movement actions.
