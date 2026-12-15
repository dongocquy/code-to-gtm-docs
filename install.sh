#!/usr/bin/env bash
# Cài skill code-to-gtm-docs lên các coding agent.
# Dùng: ./install.sh <target> [/path/to/app]
#   claude-user      -> ~/.claude/skills/code-to-gtm-docs                      (Claude Code, toàn cục)
#   claude-project   -> /path/to/app/.claude/skills/code-to-gtm-docs          (Claude Code, một dự án)
#   cursor           -> /path/to/app/.cursor/skills/ + .cursor/rules/         (Cursor)
#   agents-md        -> /path/to/app/.agents/skills/ + mục trong AGENTS.md    (Codex, Gemini CLI, agent khác)
set -euo pipefail

HERE="$(cd "$(dirname "$0")" && pwd)"
SRC="$HERE/code-to-gtm-docs"
NAME="code-to-gtm-docs"
target="${1:-}"
proj="${2:-}"

require_proj() {
  if [[ -z "$proj" ]]; then
    echo "Lỗi: cần truyền đường dẫn thư mục dự án. Ví dụ: ./install.sh $target /path/to/app" >&2
    exit 1
  fi
  if [[ ! -d "$proj" ]]; then
    echo "Lỗi: không tìm thấy thư mục dự án '$proj'" >&2
    exit 1
  fi
  proj="$(cd "$proj" && pwd)"
}

copy_skill() { # $1 = đích
  mkdir -p "$1"
  rm -rf "$1/$NAME"
  cp -R "$SRC" "$1/$NAME"
  echo "đã copy skill vào $1/$NAME"
}

POINTER="Khi người dùng yêu cầu tạo tài liệu sales/pre-sales/GTM (brochure, one-pager, pitch deck, catalog, datasheet, solution proposal, whitepaper) từ mã nguồn, hoặc cập nhật bộ tài liệu đó: đọc và làm theo SKILL.md"

case "$target" in
  claude-user)
    copy_skill "$HOME/.claude/skills" ;;
  claude-project)
    require_proj
    copy_skill "$proj/.claude/skills" ;;
  cursor)
    require_proj
    copy_skill "$proj/.cursor/skills"
    mkdir -p "$proj/.cursor/rules"
    cat > "$proj/.cursor/rules/$NAME.mdc" <<EOF
---
description: Tạo bộ tài liệu sales/pre-sales/GTM (one-pager, pitch deck, catalog, datasheet, proposal, whitepaper) từ codebase, có trích dẫn file và kiểm tra thiếu hụt tương tác
alwaysApply: false
---
$POINTER tại .cursor/skills/$NAME/SKILL.md (đọc các file trong references/ khi SKILL.md chỉ dẫn).
EOF
    echo "đã tạo .cursor/rules/$NAME.mdc" ;;
  agents-md)
    require_proj
    copy_skill "$proj/.agents/skills"
    f="$proj/AGENTS.md"
    if ! grep -q "$NAME" "$f" 2>/dev/null; then
      printf '\n## Skill: %s\n%s tại .agents/skills/%s/SKILL.md.\n' "$NAME" "$POINTER" "$NAME" >> "$f"
      echo "đã thêm mục vào $f"
    fi ;;
  *)
    sed -n '2,8p' "$0"; exit 1 ;;
esac
