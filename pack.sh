#!/usr/bin/env bash
# Đóng gói Vuship (kèm Vubuild) thành 1 file zip để gửi người khác.
#   bash pack.sh            → dist/vuship-YYYYMMDD.zip
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="${VUSHIP_DIST:-$ROOT/dist}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
ZIP="$OUT/vuship-$(date +%Y%m%d).zip"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

rsync -a --exclude '.git/' --exclude 'dist/' --exclude 'vendor/' --exclude '__pycache__/' --exclude 'content/' \
  --exclude '*.env' --exclude '.env*' --exclude 'token.json' --exclude 'client_secret*.json' --exclude '.DS_Store' \
  "$ROOT/" "$TMP/vuship/"

VUB=""
for c in "$ROOT/vendor/vubuild" "$ROOT/../vubuild"; do
  if [ -d "$c/skills" ]; then VUB="$(cd "$c" && pwd)"; break; fi
done
if [ -n "$VUB" ]; then
  mkdir -p "$TMP/vuship/vendor/vubuild"
  rsync -aL --exclude '.DS_Store' "$VUB/skills" "$TMP/vuship/vendor/vubuild/"
  [ -f "$VUB/README.md" ] && cp "$VUB/README.md" "$TMP/vuship/vendor/vubuild/"
else
  echo "CẢNH BÁO: không thấy Vubuild — gói sẽ không có quy trình làm web"
fi

LEAK="$(find "$TMP" \( -name '*.env' -o -name '.env*' -o -name 'token.json' -o -name 'client_secret*.json' \) -print)"
[ -z "$LEAK" ] || { echo "LỖI: phát hiện file bí mật, dừng đóng gói:"; echo "$LEAK"; exit 1; }

rm -f "$ZIP"
(cd "$TMP" && zip -qr "$ZIP" vuship)
echo "$ZIP"
