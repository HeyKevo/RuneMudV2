# T-031 — Open and Loot actions

- **Phase:** 3 — Shared action layer
- **Depends on:** T-028, T-025
- **Requirements:** PA-ITEM-004, PA-CTRL-002, PA-CORE-001

## Goal
Implement opening containers and looting defeated enemies as shared actions available to manual play and automation alike.

## Scope
- Implement Open/Loot: validate range and target state, resolve loot through T-025, and transfer Items into inventory.
- Handle the already-opened, empty, and out-of-range cases with distinct reasons.
- Handle inventory rejection if a constraint applies, with a clear reason.
- Emit trace entries and displayable messages.

## Out of scope
- Container and loot content (T-117).
- Automation selection of loot targets (T-069).

## Acceptance criteria
- [ ] Opening a container in range transfers its Items and marks it opened.
- [ ] Looting a defeated enemy uses the same action path as a container.
- [ ] Already-opened, empty, and out-of-range cases return distinct reasons.
- [ ] Manual and automated requests behave identically.

## Verification
- Tests: successful open and loot, repeat-open handling, empty and out-of-range reasons, manual/automation parity.

## Invariants to preserve
- One authoritative action path per capability.
