#!/usr/bin/env bash
# Đóng gói theme WordPress thành zip để upload (loại bỏ file của AI/vận hành).
# Dùng: bash build-theme-zip.sh [thư mục theme, mặc định thư mục hiện tại] [thư mục ra, mặc định ./dist]
set -euo pipefail
THEME_DIR="$(cd "${1:-.}" && pwd)"
OUT_DIR="$(mkdir -p "${2:-$THEME_DIR/dist}" && cd "${2:-$THEME_DIR/dist}" && pwd)"
[ -f "$THEME_DIR/style.css" ] || { echo "LỖI: $THEME_DIR không có style.css (không phải theme WordPress)"; exit 1; }
SLUG="$(basename "$THEME_DIR")"
VER="$(grep -m1 -i '^Version:' "$THEME_DIR/style.css" | awk '{print $2}')"
ZIP="$OUT_DIR/${SLUG}-${VER:-dev}.zip"
if command -v php >/dev/null; then
  find "$THEME_DIR" -name '*.php' -not -path '*/.claude/*' -print0 | xargs -0 -n1 php -l >/dev/null
  echo "php -l: OK"
fi
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
rsync -a --exclude '.claude/' --exclude 'content/' --exclude 'ops/' --exclude 'plans/' --exclude 'dist/' --exclude 'fb-drafts/' \
  --exclude 'yt-drafts/' --exclude 'fb-reports/' --exclude 'yt-reports/' --exclude '.env*' --exclude 'CLAUDE.md' \
  --exclude 'AUTOPILOT.md' --exclude 'vuship.json' --exclude 'vuship-*.md' --exclude 'vuship-banned-words.txt' --exclude '.git/' --exclude '.DS_Store' --exclude '__pycache__/' "$THEME_DIR/" "$TMP/$SLUG/"
rm -f "$ZIP"; (cd "$TMP" && zip -qr "$ZIP" "$SLUG")
echo "$ZIP"
