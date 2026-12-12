#!/usr/bin/env bash
# Cài Vuship cho Claude Code trên máy này. Chạy lại bao nhiêu lần cũng được.
#   bash install.sh
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$HOME/.claude/skills"

command -v python3 >/dev/null || { echo "LỖI: cần Python 3.9+ (macOS: xcode-select --install)"; exit 1; }
python3 -c 'import sys; sys.exit(0 if sys.version_info >= (3, 9) else 1)' || { echo "LỖI: Python phải từ 3.9 trở lên"; exit 1; }

if [ -e "$HOME/.vuship" ] && [ ! -L "$HOME/.vuship" ]; then
  echo "LỖI: $HOME/.vuship đã là thư mục thật — đổi tên nó rồi chạy lại"; exit 1
fi
ln -sfn "$ROOT" "$HOME/.vuship"
mkdir -p "$SKILLS_DIR" "$HOME/.config/vuship"
chmod 700 "$HOME/.config/vuship"

# link_skill <thư mục skill> <keep>: keep=1 → giữ nguyên link sẵn có (Vubuild người dùng tự cài)
link_skill() {
  local src="$1" keep="$2" name target
  name="$(basename "$src")"
  target="$SKILLS_DIR/$name"
  if [ -L "$target" ] && [ "$keep" = 1 ]; then echo "  = $name (giữ bản đang cài)"; return; fi
  if [ -e "$target" ] && [ ! -L "$target" ]; then echo "  ! $name: đã có thư mục thật ở $target, bỏ qua"; return; fi
  ln -sfn "$src" "$target"
  echo "  + $name"
}

echo "Skill Vuship:"
for d in "$ROOT"/[0-9]-*/*/; do
  [ -f "$d/SKILL.md" ] && link_skill "${d%/}" 0
done

VUB=""
for c in "$ROOT/../vubuild/skills" "$ROOT/vubuild/skills"; do
  if [ -d "$c" ]; then VUB="$(cd "$c" && pwd)"; break; fi
done
echo "Skill Vubuild (làm web):"
if [ -n "$VUB" ]; then
  for d in "$VUB"/*/; do
    [ -f "$d/SKILL.md" ] && link_skill "${d%/}" 1
  done
else
  echo "  Chưa có Vubuild — /vuship-web sẽ thiếu quy trình code (các skill đăng bài vẫn chạy)."
fi

if [ -d "$ROOT/.git" ]; then
  (cd "$ROOT" && python3 "$ROOT/engine/ap.py" security hook >/dev/null 2>&1 && echo "Đã cài git hook chặn commit lộ bí mật cho repo vuship") || true
fi

cat <<EOF

Xong. Vuship nằm ở $ROOT (lối tắt ~/.vuship).
Bước tiếp:
  1. Mở Claude Code tại thư mục dự án (web của bạn).
  2. Gõ:  /vuship setup
  3. Bảo mật: /vuship-security setup
  4. Sau đó:  /vuship auto "chủ đề bài viết"
EOF
