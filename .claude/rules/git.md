# Rune MUD Git Rules

These rules govern branching, worktrees, commits, and integration. They exist so that
parallel agent sessions can work simultaneously without losing work, corrupting `main`,
or silently resolving a conflict the owner needed to decide.

`.claude/rules/task-management.md` governs task *state*. These rules govern task *code*.
The two are independent: a task is not integrated because it is `completed`, and it is
not `completed` because it was merged.

## Authority

- `main` is the canonical master branch. It is the only long-lived branch.
- Every other branch is a disposable worktree branch that exists to be merged into `main`
  and then deleted.
- `main` must always be in a working state. Never merge or commit work to `main` that has
  not passed the verification its task requires.
- Never rewrite published history on `main`: no force-push, no rebase of `main`, no amend
  of a commit that already exists on `main`.

## Worktree isolation

All implementation work happens in a Git worktree. Never implement directly in the primary
checkout at the repository root.

- Check out from current `main`, not from another worktree branch, unless the work
  genuinely depends on unmerged work in that branch.
- Update `main` before branching so the worktree does not start from stale history.
- One worktree per unit of work, normally one task ID. Do not accumulate unrelated changes
  in a long-lived worktree.
- Name the worktree and its branch after the work: `worktree-<task-id>` or
  `worktree-<short-slug>`.
- Worktrees live under `.claude/worktrees/` and are not committed. Keep
  `.claude/worktrees/` ignored by `.gitignore`.
- Do not edit, commit into, reset, or delete a worktree owned by another session.
- A worktree is disposable. Anything not committed can be lost when the session ends.

Create the worktree from an updated `main`:

```bash
git fetch origin
git worktree add .claude/worktrees/<slug> -b worktree-<slug> main
```

## Commit discipline

Commit every change you make in the worktree.

- Commit each logically complete change as you make it. Do not batch an entire task into
  one final commit, and do not leave a change sitting uncommitted while moving on to the
  next one.
- Never end a turn with uncommitted or unstaged work in the worktree. If the work is
  incomplete, commit it with an honest work-in-progress message rather than leaving it in
  the working tree.
- Commit a code change and its tests together. A commit should not knowingly leave the
  worktree failing its own tests.
- Write messages that state the behavior change, not the file list. Reference the task ID
  when one applies: `T-027A: enforce Known State boundary in hostile selectors`.
- Do not commit secrets, local absolute paths, editor state, or build output.
- Commit `.task/state/` with the project. Never commit `.task/sessions/`, `.task/tmp/`, or
  `.task/views/`.
- Never use `--no-verify` or otherwise skip hooks. If a hook fails, fix the cause.
- `git add -A` is acceptable inside an isolated worktree, but read `git status` first so
  untracked scratch files are not swept in.

## Integration into main

Merging finished work into `main` is part of the job. Do not wait for owner instruction to
merge, and do not ask permission to merge work that meets the preconditions below.

### Preconditions

Do not begin integration unless all of these hold:

1. The work is complete for its authorized scope.
2. The required verification has actually been run and passed in the worktree.
3. The task is in a terminal state (`completed` or `blocked`) per
   `.claude/rules/task-management.md`.
4. The worktree tree is clean: everything is committed.

Blocked work may be merged only when what is already committed is coherent and safe on
`main`. If partial work would leave `main` broken, leave it on the worktree branch and say
so in the report.

### Required sequence

Integration is always this order. Never skip step 3, and never resolve conflicts on `main`.

1. **Acquire the merge lock.** `./scripts/mergectl acquire`
2. **Update `main`.** `git fetch origin` and fast-forward the primary checkout's `main` to
   the agreed upstream state.
3. **Merge `main` into the worktree branch.** Resolve every conflict here, in the
   worktree, where `main` is untouched and a bad resolution costs nothing.
4. **Re-verify after the merge.** A merged tree is new code that no one has ever built.
   Re-run the build and the relevant tests. Passing before the merge proves nothing about
   the merged result.
5. **Merge the worktree branch into `main`.** This merge must be conflict-free by
   construction. If Git reports a conflict here, `main` moved during the window: abort the
   merge, return to step 3, and repeat.
6. **Release the lock.** `./scripts/mergectl release`

The lock is held only for steps 2 through 5, never for the duration of the task.

Release the lock on every path out, including failure, abort, and blocked-by-conflict.
A lock left held stalls every other session.

### Pushing

Merging into local `main` is authorized standing work. Pushing `main` to `origin` is not:
leave `git push origin main` to the owner unless the owner has stated otherwise for the
session. Pushing a worktree branch to `origin` for backup or review is always allowed.

### After a successful merge

- Report the merge commit and what landed.
- Remove the worktree and delete its branch once the merge is confirmed:
  `git worktree remove .claude/worktrees/<slug>` then
  `git branch -d worktree-<slug>`.
- Never delete a worktree whose branch is not fully merged.

## The atomic merge lock

All merges into `main` happen under a repository-wide lock so two sessions cannot merge at
the same time and collide.

- Use `./scripts/mergectl` for every acquire and release. Do not create, edit, or delete
  the lock file by hand.
- The lock lives in the Git common directory, so it is shared by every worktree of this
  repository.
- Acquisition is atomic: exactly one session can hold the lock, and a second acquire fails
  rather than waiting silently or overwriting.
- Never take a lock held by another session. `--force` release and `--steal` exist only for
  recovering a lock orphaned by a crashed session, and only after confirming no live
  session owns it. Prefer reporting an orphaned lock to the owner.
- Do not hold the lock while running long verification that could be run before acquiring.
  Verify first, then lock, merge, and release.

```bash
./scripts/mergectl status          # who holds it, and for how long
./scripts/mergectl acquire         # fails immediately if held
./scripts/mergectl acquire --wait 300
./scripts/mergectl release
```

## Conflict resolution

Conflicts are resolved in the worktree during step 3, never on `main`.

### Resolve it yourself when the resolution is unambiguous

Resolve without asking when the correct result is determined by facts you can verify, not
by a preference you would be inventing:

- Both sides added independent entries to a list, registry, import block, or test file and
  both belong in the result.
- The conflict is textual adjacency only: the two changes touch neighboring lines but
  different behavior.
- One side is a pure rename, move, or format change and the other is a behavior change, so
  applying the behavior change to the moved code preserves both intents.
- The other side already implemented what your change was working toward, making your
  version redundant. Take theirs and verify the behavior your task required still holds.
- The conflict is in generated or derived output that can simply be regenerated.

After any resolution:

- Search the merged tree for conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`) before
  committing. Committing a marker is a defect, and Git will still report the branch as
  merged.
- Re-run the build and tests. A resolution that compiles is not a resolution that is
  correct.
- State in the merge commit message what was resolved and on what basis.

### Escalate when it is not clearly fixable

Stop and ask the owner when resolving would mean choosing between two intended behaviors,
including when:

- Both sides changed the same behavior, formula, threshold, or contract in incompatible
  ways.
- Resolving requires knowing which product decision is intended, and the specification and
  task definitions do not settle it.
- One side changes a `PA-*` requirement, an `RM-ARC-*` contract, or a project rule that the
  other side depends on.
- Either resolution would discard work that looks deliberate, and you cannot tell which is
  current.
- The merge would silently revert a behavior change someone else made on purpose.

When escalating:

1. Leave `main` untouched. Abort the in-progress merge or leave the worktree in a clearly
   marked state; do not commit a guessed resolution.
2. Release the merge lock. Do not hold it while waiting on a human.
3. Present the question in this shape:

   - **File and region:** where the conflict is.
   - **Side A:** what the `main` change does and which task or commit it came from.
   - **Side B:** what the worktree change does and which task it came from.
   - **Why it is not mechanical:** the specific decision that cannot be inferred.
   - **Options:** the concrete resolutions, with the consequence of each.
   - **Recommendation:** the option you would take and why, so the owner can confirm with
     one word.

Ask one clear question with a recommendation. Do not present an undifferentiated list of
possibilities, and do not merge a guess in order to avoid asking.

### Never

- Never resolve with a blanket `-X ours` or `-X theirs` across a merge to make conflicts
  disappear.
- Never `git checkout --ours` or `--theirs` on a whole file as a shortcut past a real
  disagreement.
- Never delete another session's work to clear a conflict.
- Never reset, revert, or force-update `main` to escape a bad merge. Fix forward with a new
  commit.
- Never merge into `main` without first merging `main` into the worktree.

## Prohibited

- Implementing directly in the primary checkout.
- Force-pushing, or rewriting any history that exists on `main`.
- Merging into `main` without holding the merge lock.
- Skipping hooks with `--no-verify`.
- Committing conflict markers, or reporting a merge as clean without checking for them.
- Claiming a build or test run that was not actually performed.
- Editing `.task/state/` directly instead of using `./scripts/taskctl`.
