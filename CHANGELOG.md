# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.1.0] - 2026-12-10

### Added

- `skills/handle-fw-port/`: fix a forward-port made by the forward-port
  bot (conflict markers, code moved on the target version, new tests on the
  target's helpers), amend the single fw commit and force-push it back.
- `skills/handle-conflicts/`: rebase your own branches onto their base,
  keeping the same commits and messages, folding fixes into their own commit
  and force-pushing the same branch; one subagent per branch for several.
- `AGENTS.template.md`: a *Reading runbot.odoo.com pages* section, mapping
  runbot build, batch and error links to the JSON API, since the HTML pages
  are not accessible to bots.
- `docs/owl/owl.llm.md`: the Owl 3 reference for coding agents (copy of the
  v3.0.0-beta.2 release asset, origin and refresh steps in
  `docs/owl/SOURCE.md`), with an *Owl code* routing rule in
  `AGENTS.template.md` that loads it only on Owl 3 checkouts.

### Changed

- README demo: the GIF now shows what the kit adds to the developer
  experience, its skills in the Claude Code `/` menu (`docs/skills.gif`,
  recorded by `docs/record_skills.py`). The install GIF and its script
  `docs/demo.sh` are removed.
- `overrides/odoo-git.md`: a commit touching several PoS modules uses the
  `pos*` scope in its header and lists the modules on a first `*: ` body
  line.
- `niche-review`: the report has a fixed layout (header table, findings
  grouped by how likely they are to come back and numbered, summary table,
  rules that passed, what was not covered).

## [1.0.0] - 2026-11-29

First public release.

### Added

- POS agents: `POS_AGENT` (POS development), `POS_TEST_AGENT` (POS tests) and
  `WORKTREE_AGENT` (new Odoo worktree setup), with name and description.
- Skills: `odoo-pos` (trace POS frontend/backend flows) and `niche-review`
  (review a change against the review comments you received before).
- `install.sh`: writes the project `AGENTS.md` from `AGENTS.template.md`,
  detects the Odoo handle from an `@odoo.com` git email, links kit and
  community skills as `/commands` (`--skills`), and sets up niche-review
  (`--niche` / `--no-niche`).
- Overrides of community skills: comment rules, POS naming rules and git
  rules (draft pull requests by default, reference and link the breaking
  commit, technical names in backticks in commit messages).
- `scripts/pr_review_comments/`: fetch and query your PR review comments,
  stdlib only, data kept local and git-ignored.
- MIT license, contributing guide, issue and PR templates, CI (ShellCheck,
  Ruff, install smoke test), demo GIF and social preview image.

### Changed

- Simplified the install and README; removed the unused `github_login`
  setting.

[Unreleased]: https://github.com/parp-odoo/pos-agent-kit/compare/v1.1.0...HEAD
[1.1.0]: https://github.com/parp-odoo/pos-agent-kit/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/parp-odoo/pos-agent-kit/releases/tag/v1.0.0
