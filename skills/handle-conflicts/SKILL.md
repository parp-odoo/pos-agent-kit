---
name: handle-conflicts
description: >-
  Rebase the user's own Odoo branch (community, plus its enterprise companion
  when one exists) onto the fresh base and resolve the conflicts, keeping the
  same commits and messages, porting upstream changes into the branch's new
  layout and helpers, folding every fix into the commit it belongs to, then
  force-pushing the same branch. Handles one branch or several at once, one
  subagent per branch. Use when asked to resolve conflicts, rebase or update a
  branch or PR on its base, or "continue the rebase". Not for bot
  forward-ports (`-fw` branches): use handle-fw-port.
---

# Resolving conflicts on your own branch

Paths and names (`<project_root>`, `<worktree_root>`, `<odoo_handle>`) come
from the *Settings* of the project `AGENTS.md`. For POS modules also follow
`pos-agent-kit/agents/POS_AGENT.md`, and `POS_TEST_AGENT.md` when the branch
changes tests.

## Rules

These come from corrections on earlier rebases; follow them unless the user
says otherwise.

- **Same branch.** Work in a worktree on the existing branch and push it
  back. Do not create a `-v2` or any other copy branch: "resolve it in a
  separate branch / worktree" means a separate worktree, not a new branch
  name.
- **Same commits.** No new commits, no changed messages. The number of
  commits and every message are identical before and after.
- **Fixes in their own commit.** A fix needed after the rebase goes into the
  commit that introduced the code it fixes, not into the tip and not into a
  new commit.
- **Lose nothing from either side.** When upstream changed or added tests
  (or code) in files the branch moved, merged or rewrote, port those changes
  into the branch's new files, written with the branch's new helpers,
  fixtures and records. Keep every upstream test; keep every branch change.
- **Repositories stay aligned.** When the branch has an enterprise
  companion, rebase it onto the fresh enterprise base too, even if only
  community conflicts.

## 1. Gather

For each branch, before changing anything:

- Repository, dev remote (`odoo-dev`, `ent-dev`; check `git remote -v`) and
  base. Take the base from the PR when one is given
  (`gh pr view <n> --json baseRefName`), else verify it by ancestry; a branch
  prefix is a hint, not proof.
- Fetch the base fresh from the official remote and the branch from the dev
  remote. If the local branch and the remote tip differ, stop and ask which
  one is right.
- Record the remote tip sha (for the lease) and the commit list, and save
  the messages to the scratchpad:
  `git log --format=%B <official>/<base>..<branch> > before.txt`.

## 2. Workspace

Follow `pos-agent-kit/agents/WORKTREE_AGENT.md`: category from the work
(`IMP`, `FIX`, ...), reuse the existing local branch, never switch, stash or
reset the main checkouts. A rebase already in progress in a worktree is
continued there ("continue the rebase"), not restarted.

## 3. Rebase and resolve

`git rebase <official>/<base>` in each worktree. For each stop:

1. List the conflicted files (`git diff --name-only --diff-filter=U`) and
   note which branch commit is being applied.
2. Find what upstream did to each file:
   `git log --oneline <old merge-base>..<official>/<base> -- <path>`, then
   read those commits. For a file the branch moved or deleted, look at the
   old path: upstream changes there must be carried to the new location.
3. Resolve by keeping upstream's change and re-applying the branch's intent
   on top. Additive conflicts (imports, helpers, test methods, manifest
   lists, asset bundles, security CSV rows) are usually a union.
   Conflicts that only concern code the branch replaced (old class headers,
   old setup) take the branch side, after checking nothing new from upstream
   is in them.
4. No markers left, `py_compile` the changed Python files, then
   `git add` and `GIT_EDITOR=true git rebase --continue`.

### Semantic conflicts

After the rebase, look for breakage that git did not flag:

- Symbols the branch renames or removes that new upstream code now uses,
  and new upstream code using helpers or fixtures the branch replaced.
- Files upstream moved (a JS plugin, a test file) that the branch still
  imports or patches at the old path.
- In both repositories: imports of test modules or classes the branch
  removed (`git grep` community and enterprise).

### Putting a fix in the right commit

```bash
git commit --fixup=<sha of the commit it belongs to>
GIT_SEQUENCE_EDITOR=true git rebase -i --autosquash <official>/<base>
```

For the tip commit, `git commit --amend --no-edit` is enough. If git has no
committer identity, pass the author's as `GIT_COMMITTER_NAME` /
`GIT_COMMITTER_EMAIL` on that command only; never edit git config. Never add
a `Co-authored-by` trailer.

## 4. Verify

- `git log --format=%B <official>/<base>..HEAD` matches `before.txt`, with
  the same number of commits.
- `git range-diff <old base>..<old tip> <official>/<base>..HEAD`: the only
  changes are the resolutions and ported upstream changes.
- `git diff --check`, lint the changed files (ruff or pylint errors-only,
  ESLint with the repository config).
- **Tests**, when the request asks ("test the intended behaviour", "confirm
  by running tests"); otherwise do not run them, say so and give the command.
  When running:
  - fresh database per run, from the task worktrees only;
  - the test classes and tours touched by the resolution, the branch's own
    tests, and the Hoot suites of changed JS modules; not whole suites unless
    asked;
  - for a failure that looks unrelated, run the same tags on a plain base
    worktree: the same failure there means it comes from the base, and is
    reported, not fixed;
  - a failure caused by the branch is fixed in the commit it belongs to.
- Runbot links in the request: read them through the JSON API (see the
  project `AGENTS.md`) and fix their errors in the respective commits.

## 5. Push

Push only when the request asks for it, and not while branch-caused
failures remain. Same branch, dev remote, lease pinned to the recorded sha,
each repository:

```bash
git push --force-with-lease="$B:$OLD_SHA" <dev-remote> "$B"
git ls-remote <dev-remote> "$B"      # confirm the new sha
```

## Several branches at once

Do the gathering yourself first (step 1 for every branch: fetch, base, tip
sha, commit list), then start one subagent per branch in parallel, each in
its own worktree. When the user asks for low-level or cheap agents, set that
on each agent. Give each a complete brief:

- branch, PR link, base, repository paths, remotes, the recorded tip sha and
  the commit list (and the enterprise companion's, if any);
- the *Rules* above and the files to read: this skill, `WORKTREE_AGENT.md`,
  `POS_AGENT.md` (and `POS_TEST_AGENT.md` for test branches);
- which tests to run, if any, and that it uses a fresh database and drops it;
- the exact push command with its lease, and "do not push if branch-caused
  failures remain";
- the report: conflicted files and how each was resolved, tests and
  results, new HEAD shas, push results, worktree paths.

Report each branch as its agent finishes.

## Report

Per branch and repository: old sha → new sha, pushed or not, conflicted
files and how each was resolved, upstream changes ported into the branch's
layout, fixes folded into which commit, tests run and results (and failures
shown to come from the base), workspace path and databases created.

## Cleanup

When asked: check each worktree is clean and matches the pushed sha, then
`git worktree remove`, delete branches created only for the task (base
worktrees for comparison runs included), `git worktree prune`, `dropdb` the
task's databases and remove their filestores, delete scratch logs. Leave
anything this task did not create and list it.
