# pos-agent-kit

Make your AI coding agent an Odoo POS developer: agents, skills and a review against your past PR comments, set up in one command.

[![CI](https://github.com/parp-odoo/pos-agent-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/parp-odoo/pos-agent-kit/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/parp-odoo/pos-agent-kit)](https://github.com/parp-odoo/pos-agent-kit/releases/latest)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

<p align="center"><img src="docs/skills.gif" alt="pos-agent-kit demo: the Claude Code / menu lists /odoo-git, /odoo-pos, /odoo-review, /odoo-security, /odoo-guidelines and /niche-review after install" width="800"></p>

Run from your Odoo project root (the folder that holds `community/`):

```bash
git clone https://github.com/parp-odoo/pos-agent-kit && pos-agent-kit/install.sh --skills
```

It works on top of the community Odoo skills in `community/skills/` (read in
place, never copied) with Claude Code, Codex or any agent that reads `AGENTS.md`.

## Contents

| Path | What |
| --- | --- |
| `AGENTS.template.md` | Project `AGENTS.md`: settings, routing, overrides, precedence |
| `install.sh` | Writes `<project>/AGENTS.md` from the template |
| `agents/` | `POS_AGENT`, `POS_TEST_AGENT`, `WORKTREE_AGENT` |
| `skills/odoo-pos/` | POS frontend/backend flow tracing |
| `skills/niche-review/` | Review against comments you received before |
| `skills/handle-fw-port/` | Fix and push forward-ports made by the forward-port bot |
| `skills/handle-conflicts/` | Rebase your branches onto their base and resolve conflicts |
| `overrides/` | Your changes to community skills (`odoo-git.md`, `comments.md`) |
| `scripts/pr_review_comments/` | Fetch/query PR review comments for niche-review |
| `tests/smoke.sh` | Install smoke test (run by CI) |
| `docs/` | Demo GIF and the script that records it, social preview image |

## Setup

1. Clone the kit into the Odoo project root, next to `community/`:

   ```bash
   git clone https://github.com/parp-odoo/pos-agent-kit
   ```

2. Write the project `AGENTS.md` with your settings:

   ```bash
   pos-agent-kit/install.sh --handle <your-odoo-handle> --skills   # e.g. --handle parp
   ```

   > The handle is used in branch names, e.g. `master-my-fix-parp`.

   `--skills` makes the kit and community skills available as `/niche-review`,
   `/odoo-pos`, `/odoo-review`, ... in Claude Code, by linking them into
   `~/.claude/skills/` (your home, not the project; nothing is copied). Re-run
   it after pulling `community/` to pick up new skills. An existing `AGENTS.md`
   is never overwritten (merge `AGENTS.template.md` into it by hand); run
   `install.sh --help` for the other options.

3. niche-review: the installer then asks whether to set it up `[y/N]`. On
   `y`, paste a GitHub token with read access to pull requests (input is
   hidden); it is saved to `.env` in the project root and your review comments
   are fetched. Refresh them later with:

   ```bash
   python3 pos-agent-kit/scripts/pr_review_comments/fetch_pr_comments.py
   ```

4. Restart the agent session.

## Notes

- Do not edit `community/skills/`; put changes in `overrides/` and
  list them in `AGENTS.template.md`.
- The template is not named `AGENTS.md` so harnesses don't load its
  placeholders as instructions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to run the checks and open a
pull request, and [CHANGELOG.md](CHANGELOG.md) for what changed in each release.
Questions go to [Discussions](https://github.com/parp-odoo/pos-agent-kit/discussions).
