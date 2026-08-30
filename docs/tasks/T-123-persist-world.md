# T-123 — Persist world discovery and Seal state

- **Phase:** 12 — Persistence and metrics
- **Depends on:** T-122
- **Requirements:** PA-SAVE-002, PA-MAP-001, PA-SEAL-007

## Goal
Persist the world knowledge and Seal identity needed for a coherent reload and continued navigation.

## Scope
- Persist discovered Overworld and Seal Tile connections required for navigation.
- Persist the current active or generated Seal identity and the generated Map where applicable.
- Persist Node depletion and respawn state, and container opened state, where coherence requires it.
- Restore or regenerate the Seal Map deterministically from its stored identity.

## Out of scope
- Final Seal lifetime, collapse, and repopulation rules, which are deferred.

## Acceptance criteria
- [ ] Discovered connections persist and the map reflects them after reload.
- [ ] An active Seal restores or regenerates to the same Map from its identity.
- [ ] Node and container state restore coherently.
- [ ] Route return-to-start still works after reload using known connections.

## Verification
- Tests: discovery round-trip, deterministic Seal restoration, and content state round-trip. Client run: generate a Seal, save, reload, and confirm the same Map.

## Invariants to preserve
- Discovered navigation state must persist; undiscovered state must not leak in through save data.
