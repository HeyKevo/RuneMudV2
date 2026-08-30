# T-102A — Gambit accessibility verification

- **Phase:** 8 — Authoring UX
- **Depends on:** T-102, T-097
- **Requirements:** PA-UX-001, PA-UX-002, PA-UX-003, PA-CORE-004

## Goal
Evaluate whether common automation is genuinely Gambit-like for a new player, while reporting external validation honestly when no tester is available.

## Scope
- Write a repeatable usability procedure for an implementation-naive tester to author:

```text
Self HP < 50% -> Heal
Enemy Detected -> Engage/Attack Nearest
```

- Require use of Simple View only, with no external documentation, internal IDs, or graph wiring.
- Record time, confusion, incomplete steps, and outcome.
- Produce a repository usability record with one status: `Passed`, `Failed`, or `Unverified - Independent Tester Unavailable`.
- If no tester exists, complete the task by recording the unverified status, reason, exact pending procedure, and owner/follow-up condition. Do not check or claim tester-observation criteria that were not performed.

## Out of scope
- Silently modifying the editor in response to findings.
- Advanced graph composition.

## Acceptance criteria
- [ ] The written procedure exists and is runnable without implementation knowledge.
- [ ] A usability record exists with Passed, Failed, or explicitly Unverified status.
- [ ] If run, both rule attempts, time, confusion, and incomplete steps are recorded truthfully.
- [ ] If unrun, the record explicitly states no independent result exists and preserves the exact pending procedure.
- [ ] No unperformed observation is claimed.

## Verification
- Run with an independent tester when available. Otherwise inspect the Unverified record for completeness and carry that status to T-138.

## Invariants to preserve
- Task completion means the validation state is honestly recorded; it does not convert Unverified into Passed.
