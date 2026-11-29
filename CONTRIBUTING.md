# Contributing

Thanks for helping. Bug reports, fixes to the agents and skills, and new
review rules are all welcome.

## How to help

1. **Fork and clone** into an Odoo project root, next to `community/`:

   ```bash
   git clone https://github.com/<you>/pos-agent-kit
   ```

2. **Make your change.** Keep agent and skill files short and specific; never
   edit `community/skills/` (changes to community skills go in `overrides/`
   and are listed in `AGENTS.template.md`).

3. **Run the checks** (the same ones CI runs):

   ```bash
   bash tests/smoke.sh                                  # install.sh end to end, in a temp dir
   shellcheck install.sh docs/demo.sh tests/smoke.sh
   ruff check --isolated --select E9,F scripts/
   ```

4. **Open a pull request** against `master`, fill in the template, and
   describe what the agent did before and after your change.

## Updating the demo GIF

`docs/demo.gif` is recorded from `docs/demo.sh` (needs `asciinema` and `agg`):

```bash
asciinema rec -c "bash docs/demo.sh" --cols 104 --rows 22 docs/demo.cast
agg --font-size 18 --theme monokai --last-frame-duration 4 docs/demo.cast docs/demo.gif
```

## Questions

Ask in [Discussions](https://github.com/parp-odoo/pos-agent-kit/discussions)
rather than opening an issue.
