#!/usr/bin/env bash
# Install the product-factory skill and its agents into ~/.claude.
#   ./install.sh          copy files (default)
#   ./install.sh --link   symlink files, so `git pull` updates the installed copy
set -euo pipefail

mode="copy"
case "${1:-}" in
  --link) mode="link" ;;
  "") ;;
  *) echo "usage: $0 [--link]" >&2; exit 1 ;;
esac

repo="$(cd "$(dirname "$0")" && pwd)"
claude_dir="${CLAUDE_CONFIG_DIR:-$HOME/.claude}"
skill_src="$repo/skills/product-factory"
skill_dst="$claude_dir/skills/product-factory"
agents_dst="$claude_dir/agents"

mkdir -p "$claude_dir/skills" "$agents_dst"

backup() {
  # Keep an existing real file/folder as <name>.bak-<timestamp>; replace an old symlink silently.
  local target="$1"
  if [ -L "$target" ]; then
    rm "$target"
  elif [ -e "$target" ]; then
    mv "$target" "$target.bak-$(date +%Y%m%d%H%M%S)"
    echo "  backed up existing $(basename "$target")"
  fi
}

install_one() {
  local src="$1" dst="$2"
  backup "$dst"
  if [ "$mode" = "link" ]; then
    ln -s "$src" "$dst"
  else
    cp -R "$src" "$dst"
  fi
}

echo "Installing product-factory ($mode) into $claude_dir"
install_one "$skill_src" "$skill_dst"
echo "  skill  → $skill_dst"
for agent in "$repo"/agents/pf-*.md; do
  install_one "$agent" "$agents_dst/$(basename "$agent")"
  echo "  agent  → $agents_dst/$(basename "$agent")"
done
echo "Done. Start a new Claude Code session and run /product-factory."
