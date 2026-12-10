#!/usr/bin/env bash
# Smoke test: run install.sh against a fake Odoo project and a fake HOME,
# then check AGENTS.md and the skill links. Nothing outside a temp dir is touched.
#
#   bash tests/smoke.sh
set -euo pipefail

KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
export HOME="$TMP/home"
PROJECT="$TMP/odoo"

for s in odoo-git odoo-guidelines; do
    mkdir -p "$PROJECT/community/skills/$s"
    printf -- '---\nname: %s\n---\n' "$s" > "$PROJECT/community/skills/$s/SKILL.md"
done
mkdir -p "$PROJECT/pos-agent-kit"
(cd "$KIT" && tar --exclude=.git -cf - .) | (cd "$PROJECT/pos-agent-kit" && tar -xf -)

fail() { echo "FAIL: $*" >&2; exit 1; }

"$PROJECT/pos-agent-kit/install.sh" --handle smoke --skills --no-niche </dev/null

agents="$PROJECT/AGENTS.md"
[ -f "$agents" ] || fail "AGENTS.md not written"
# shellcheck disable=SC2016  # backticks are literal Markdown
grep -q '`odoo_handle` | `smoke`' "$agents" || fail "handle not set"
grep -q "\`project_root\` | \`$PROJECT\`" "$agents" || fail "project_root not set"
! grep -q '_value>' "$agents" || fail "placeholder left in AGENTS.md"
for s in odoo-git odoo-guidelines odoo-pos niche-review handle-fw-port handle-conflicts; do
    [ -f "$HOME/.claude/skills/$s/SKILL.md" ] || fail "skill /$s not linked"
done

# A second run must leave an existing AGENTS.md untouched.
echo "# mine" > "$agents"
"$PROJECT/pos-agent-kit/install.sh" --no-niche </dev/null >/dev/null
[ "$(cat "$agents")" = "# mine" ] || fail "existing AGENTS.md was overwritten"

# Scripts: --help must work without a token or network.
python3 "$PROJECT/pos-agent-kit/scripts/pr_review_comments/fetch_pr_comments.py" --help >/dev/null
python3 "$PROJECT/pos-agent-kit/scripts/pr_review_comments/query_comments.py" --help >/dev/null

echo "OK: smoke test passed"
