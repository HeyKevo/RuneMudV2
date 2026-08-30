# T-087 — Movement Stop hard failure

- **Phase:** 7 — Weaves, Rune Sets, runtime
- **Depends on:** T-086, T-079
- **Requirements:** PA-EXEC-021, PA-EXEC-026, PA-EXEC-022, PA-UI-006

## Goal
Implement Movement Stop as the one hard automation failure: it stops the entire runtime and tells the player why.

## Scope
- Enter Movement Stop when an active Movement behavior cannot perform a required route transition, cannot reach its required route start, or cannot reach a required movement target.
- On Movement Stop: halt the entire Automation Runtime, alert the player with the specific reason, and leave the Character playable manually.
- Keep this strictly distinct from ordinary soft failures such as a missing tool or a depleted Node.
- Trace the Movement Stop event with its reason and context.

## Out of scope
- Non-movement failures, which stay soft (T-083).

## Acceptance criteria
- [ ] A route step requesting a nonexistent exit enters Movement Stop and stops the runtime.
- [ ] An unreachable route start enters Movement Stop.
- [ ] The player receives a specific visible reason, such as No North Exit.
- [ ] The Character remains manually playable after Movement Stop.
- [ ] A missing tool never triggers Movement Stop.

## Verification
- Tests: missing-exit Movement Stop, unreachable route start, runtime halted, reason surfaced, manual play still available, and soft failures not escalating.

## Invariants to preserve
- Movement Stop is a distinct hard-failure state with a clear player-visible reason.
