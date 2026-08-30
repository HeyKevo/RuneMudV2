# T-003 — Headless domain test harness

- **Phase:** 0 — Project foundation
- **Depends on:** T-002
- **Requirements:** PA-CORE-005, PA-CORE-006

## Goal
Stand up an automated test project that executes simulation/domain logic without rendering, reachable through one documented command.

## Scope
- Add a test project/assembly targeting the domain layer.
- Add one trivial passing test to prove the harness runs.
- Document the command to run the full suite and to run a filtered subset.
- If the engine test runner is unreliable headlessly, document how results are captured and always read the result artifact rather than trusting an exit code.

## Out of scope
- Rendering, UI, or integration tests against the running client.

## Acceptance criteria
- [ ] A single documented command runs the suite and reports pass/fail.
- [ ] Tests execute with no rendering dependency.
- [ ] The result artifact location is documented.

## Verification
- Run the suite; record the actual pass/fail output.

## Invariants to preserve
- Core simulation behavior stays testable without rendering for the life of the project.
