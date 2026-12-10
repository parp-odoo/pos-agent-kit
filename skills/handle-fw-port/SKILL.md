---
name: handle-fw-port
description: >-
  Fix a forward-port made by the Odoo forward-port bot: a
  `<target>-<source>-<topic>-<handle>-<id>-fw` branch or its fw PR, usually
  with conflict markers committed into it or code that no longer fits the
  target version. Resolves it in a separate worktree, adapts the code and the
  new tests to the target, amends the single fw commit without touching its
  message, and force-pushes it back to the dev remote. Use when asked to
  handle, fix, adapt or resolve a forward-port / fw-port, or given a `-fw`
  branch or a forward-port PR link. For rebasing your own branch onto its
  base, use handle-conflicts instead.
---

# Forward-port handling

The bot's port is one commit on the target branch. The job is to make that
commit correct **on the target version**, keep it one commit with the bot's
message, and push it back to the same branch. The target branch is the truth;
the original commit gives the intent.

Paths and names (`<project_root>`, `<worktree_root>`, `<odoo_handle>`) come
from the *Settings* of the project `AGENTS.md`. For POS modules also follow
`pos-agent-kit/agents/POS_AGENT.md`.

## 1. Identify the port

- **Repository and remote.** `odoo-dev:<branch>` is community, `ent-dev:<branch>`
  is enterprise. With a bare branch name, `git ls-remote` both dev remotes.
  Discover remote names (`git remote -v`); usual ones are `odoo`/`odoo-dev`,
  `ent`/`ent-dev`, `origin` for x.
- **Branch anatomy.** In `saas-19.3-18.0-pos-foo-parp-595757-fw` the first
  version is the target and the second the branch the fix was first made on.
  Verify the target: the fw commit's parent must be on
  `<official>/<target>` (`git merge-base --is-ancestor <fw>^ <official>/<target>`).
  Never trust the name alone.
- **PR link instead of a branch.** `gh` may not be logged in, and enterprise
  is private to the API. Fall back to git:
  `git fetch <official> pull/<n>/head:refs/remotes/<official>/pr/<n>`, find the
  target by testing the parent against the version branches, and find the
  head branch with `git ls-remote <dev-remote> | grep <fw sha>`.
- **Original commit.** Read the message (`git log -1 --format=%B <fw>`). The
  `X-original-commit: <sha>` trailer names the commit being ported; fetch it
  and read it (`git show <sha>`) for the intent.
- **Earlier port in the chain.** For a port to saas-19.3 from 18.0 there is
  often a 19.0 port already (`git ls-remote <dev-remote> '*<topic>*'`). The
  closest earlier port has already solved the older conflicts; compare with it.
- **State of the port.**
  - Conflict markers committed by the bot:
    `git show <fw> | grep -nE '^\+(<<<<<<<|\|\|\|\|\|\|\||=======$|>>>>>>>)'`.
  - Behind the target and conflicting with it:
    `git rev-list --count <fw>..<official>/<target>`; if the port no longer
    applies on the fresh tip, rebase it onto `<official>/<target>` in step 3.
  - No markers but asked to "adapt": the code applied textually, but the
    target may still need changes (step 3, *Drift*).

## 2. Workspace

Follow `pos-agent-kit/agents/WORKTREE_AGENT.md`:

- Category `FIX` (or the original's category), task slug from the topic with
  `-fw`, for example `<worktree_root>/FIX/pos-urbanpiper-charges-fw/`.
- Track the existing remote fw branch in the repository the port lives in.
  Create the companion repositories on the same branch name from the target
  base, then `git branch --unset-upstream` on them, so a plain `git push`
  can never land on the official version branch.
- Never work in, switch or stash the main checkouts; they often carry
  uncommitted work.

## 3. Resolve on the target version

The bot uses diff3 markers labelled with commit shas:
`<<<<<<< <target side>`, `||||||| <base>`, `=======`, `>>>>>>> <original>`.
Map each label to its side before editing. Never resolve by picking a side
wholesale: keep the target's code and re-apply the original's intent on it.

### Drift to look for

Check each of these against the target (`git grep` / `git show <official>/<target>:<path>`):

- **File moved or removed on the target.** The bot may paste the whole old
  file back (a controller whose logic moved into models). `git rm` the
  resurrected file and port the change to where the logic lives now; find it
  by grepping the function names on the target.
- **Signature or data changed.** A parameter renamed or replaced
  (`pos_config` became `urbanpiper_store`), a value now read from another
  record. Keep the target's signature and adapt the fix to it.
- **Tests moved to another file or class, or helpers refactored.** Put the
  new test where the target keeps that kind of test, written with the
  target's helpers and fixtures, and drop the old copy from the conflicted
  file.
- **Tests or tours deleted on the target.** Keep them deleted, add only the
  new test or tour, and drop imports that became unused.
- **Non-conflicting hunks.** They applied, but check they still make sense:
  callers and overrides in other modules and in enterprise
  (`git grep` over community and enterprise at the target), dead code left
  behind. Keep a stable-version API in place unless the original removed it.

### The tests the fix adds

Adapt them even when they did not conflict:

- Build records with the target's existing test helpers (for example a
  module's `_create_..._test_order`) rather than by hand. If a helper lacks a
  parameter, add it as an optional keyword argument whose default keeps the
  current behavior for the other callers.
- Look for target-only tests that depended on the old behavior and update
  their expectations if the fix changes them.

## 4. Check

- No markers left (`git grep -nE '^(<<<<<<<|\|\|\|\|\|\|\||=======$|>>>>>>>)' -- <files>`),
  `git diff --check`, `py_compile` on the changed Python files, ruff or
  pylint errors-only, ESLint on changed JS with the repository's config.
- Compare with the original commit
  (`diff <(git show <original>) <(git show HEAD)`): the only differences
  should be the adaptations from step 3.
- **Tests.** Most forward-port requests say "test it"; run them then. If the
  request does not ask, do not run them: say so and give the exact command.
  When running:
  - fresh database named after the task, never an existing one;
  - only the modules and classes the commit touches plus the new tests:
    `--test-tags /<module>:<Class>`, `-i <modules> --stop-after-init`, a free
    `--http-port`, `--log-level=test`;
  - addons path made of target-version worktrees only (a community worktree
    at the target when the port is in enterprise);
  - run in the background, log to the scratchpad, report the pass/fail count.

## 5. Amend and push

- The port stays one commit with the bot's message unchanged, trailers
  (`X-original-commit`, `Part-of`) included: `git commit --amend --no-edit`,
  or `GIT_EDITOR=true git rebase --continue` after a rebase. Never add a
  `Co-authored-by` trailer.
- If git has no committer identity, pass the commit author's as
  `GIT_COMMITTER_NAME`/`GIT_COMMITTER_EMAIL` on that one command; never edit
  git config.
- Push to the same branch on the dev remote, with a lease pinned to the sha
  you started from, never to the official remote and never to a new branch:

  ```bash
  git push --force-with-lease="$B:$OLD_SHA" <dev-remote> "HEAD:$B"
  git ls-remote <dev-remote> "$B"      # confirm the new sha
  ```

- Push when the request asks for it (forward-port requests usually do).
  Review remarks afterwards (`use .get here`) go into the same commit: amend,
  same message, push with a new lease.

## 6. Report

- Branch, repository, old sha → new sha, whether it was pushed.
- Per conflicted file: what the target changed and how the fix was re-applied.
- Other adaptations (moved tests, helper changes, target-only tests updated).
- Tests run and results, or "not run" plus the command.
- Workspace path, databases created.

## 7. Cleanup

When asked, or when the request includes it:

1. Check each worktree is clean and its HEAD matches the pushed sha.
2. `git worktree remove` each one, delete the local branches created for the
   task (including `fw-pr-<n>` or `refs/remotes/<official>/pr/<n>` refs
   fetched for it), `git worktree prune`.
3. `dropdb` each test database created for the task and remove its
   filestore (`~/.local/share/Odoo/filestore/<db>`); delete scratch logs and
   empty task folders.
4. Touch nothing that this task did not create; list anything left.
