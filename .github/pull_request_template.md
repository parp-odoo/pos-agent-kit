## What and why

<!-- What this changes, and the agent behavior or bug that motivated it. -->

## Checks

- [ ] `bash tests/smoke.sh` passes
- [ ] `shellcheck install.sh docs/demo.sh tests/smoke.sh` is clean
- [ ] `ruff check --isolated --select E9,F scripts/` is clean
- [ ] No files under `community/skills/` were edited (use `overrides/`)
- [ ] `CHANGELOG.md` updated under `[Unreleased]` if users will notice the change
