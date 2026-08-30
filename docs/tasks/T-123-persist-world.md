# T-123 — Persist world discovery and Seal state

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-122
- **Architecture contracts:** RM-ARC-015, RM-ARC-020
- **Requirements:** PA-SAVE-002, PA-MAP-001, PA-SEAL-007

## Goal
Persist the world knowledge and Seal identity needed for a coherent reload and continued navigation.

## Scope
- Persist the three exit knowledge states separately (RM-ARC-015): visible or known exits, destination-known
  state, and traversed connections. Restoring must not collapse a visible exit with an unknown destination
  into a discovered connection.
- Persist discovered Overworld and Seal Tile connections required for navigation.
- Persist the current active or generated Seal identity and the generated Map where applicable.
- Persist Node depletion and respawn state as a due time or remaining duration on the simulation clock, and
  container opened state, where coherence requires it (RM-ARC-001).
- Restore or regenerate the Seal Map deterministically from its stored identity.

## Out of scope
- Final Seal lifetime, collapse, and repopulation rules, which are deferred.

## Acceptance criteria
- [ ] Discovered connections persist and the map reflects them after reload.
- [ ] An active Seal restores or regenerates to the same Map from its identity.
- [ ] Node and container state restore coherently, and a pending respawn resumes correctly through the
      simulation clock rather than restarting or firing immediately.
- [ ] A visible exit with an unknown destination restores as exactly that, not as a discovered connection.
- [ ] All three exit knowledge states survive the round trip independently.
- [ ] Route return-to-start still works after reload using known connections.

## Verification
- Tests: independent round-trip of all three exit knowledge states, deterministic Seal restoration from its
  canonical identity, durable respawn timer restoration, and content state round-trip. Client run: generate a
  Seal, save, reload, and confirm the same Map.

## Invariants to preserve
- Discovered navigation state must persist; undiscovered state must not leak in through save data.
