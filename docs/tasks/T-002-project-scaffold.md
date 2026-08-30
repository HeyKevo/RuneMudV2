# T-002 — Project scaffold, build, and run recipe

- **Phase:** 0 — Project foundation
- **Depends on:** T-001
- **Requirements:** PA-CORE-007

## Goal
Create an empty but buildable and runnable project skeleton with a documented, repeatable build and run recipe.

## Scope
- Initialize the engine project, source layout, and version-control ignores.
- Produce a standalone build of an empty client and confirm it launches.
- Document the exact commands for restore/install, build, run the client, and produce a standalone build.
- Add the run recipe to the repository so later tasks can exercise end-to-end paths.

## Out of scope
- Gameplay systems, art, or UI beyond proving the client launches.

## Acceptance criteria
- [ ] Documented build and run commands succeed from a clean checkout.
- [ ] A standalone client build is produced and launches to a blank or placeholder screen.
- [ ] Source, content/data, and test locations are established and documented.

## Verification
- Run the documented build command and the documented run command; record the actual output.

## Invariants to preserve
- The client is standalone; do not adopt a browser-only delivery path.
