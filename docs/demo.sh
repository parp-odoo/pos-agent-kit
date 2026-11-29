#!/usr/bin/env bash
# Scripted demo used to record docs/demo.gif. It runs in a throwaway temp
# directory with a fake Odoo checkout and a fake HOME; nothing real is touched.
#
#   asciinema rec -c "bash docs/demo.sh" --cols 104 --rows 22 docs/demo.cast
#   agg --font-size 18 --theme monokai --last-frame-duration 4 docs/demo.cast docs/demo.gif
set -euo pipefail

DEMO="$(mktemp -d)"
trap 'rm -rf "$DEMO"' EXIT
export HOME="$DEMO/home"
mkdir -p "$HOME/odoo"
for s in odoo-git odoo-guidelines odoo-review odoo-security odoo-web-guidelines; do
    mkdir -p "$HOME/odoo/community/skills/$s"
    printf -- '---\nname: %s\n---\n' "$s" > "$HOME/odoo/community/skills/$s/SKILL.md"
done
cd "$HOME/odoo"

type_run() {
    printf '\033[1;32m~/odoo\033[0m $ '
    local i
    for ((i = 0; i < ${#1}; i++)); do printf '%s' "${1:i:1}"; sleep 0.03; done
    sleep 0.4; echo
    eval "$1" 2>&1 | sed "s#$HOME#/home/dev#g"   # hide the temp path
    sleep 1.5
}

type_run "git clone -q https://github.com/parp-odoo/pos-agent-kit"
type_run "pos-agent-kit/install.sh --handle demo --skills --no-niche"
type_run "grep -A4 '^| Name' AGENTS.md"
sleep 1
