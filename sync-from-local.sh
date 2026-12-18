#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
local_dir="$HOME/.codex/skills"
plugins="$HOME/.codex/plugins/cache/claude-cowork/anthropic-skills"
for file in */*/SKILL.md; do
  name=$(basename "$(dirname "$file")")
  src="$local_dir/$name"
  if [[ ! -f "$src/SKILL.md" ]]; then
    matches=("$plugins"/*/skills/"$name")
    if [[ ${#matches[@]} != 1 || ! -f "${matches[0]}/SKILL.md" ]]; then
      echo "请手动定位 $name"; continue
    fi
    src="${matches[0]}"
  fi
  case "$name" in
    feishu-cli-first) cp "$src/SKILL.md" "$file" ;;
    *) diff -qr -x .DS_Store -x __pycache__ "$src" "$(dirname "$file")" || echo "请人工复核差异，保留公开版脱敏配置" ;;
  esac
done
bash scrub.sh
git status --short
