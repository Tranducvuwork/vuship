#!/usr/bin/env bash
# Đóng gói Vuship (đã gồm Vubuild trong vubuild/) thành 1 file zip để gửi người khác.
#   bash pack.sh            → dist/vuship-YYYYMMDD.zip
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
OUT="${VUSHIP_DIST:-$ROOT/dist}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
ZIP="$OUT/vuship-$(date +%Y%m%d).zip"
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT

rsync -a --exclude '.git/' --exclude 'dist/' --exclude '__pycache__/' --exclude 'content/' \
  --exclude '*.env' --exclude '.env*' --exclude 'token.json' --exclude 'client_secret*.json' --exclude '.DS_Store' \
  "$ROOT/" "$TMP/vuship/"

LEAK="$(find "$TMP" \( -name '*.env' -o -name '.env*' -o -name 'token.json' -o -name 'client_secret*.json' \) -print)"
[ -z "$LEAK" ] || { echo "LỖI: phát hiện file bí mật, dừng đóng gói:"; echo "$LEAK"; exit 1; }

python3 "$ROOT/engine/ap.py" security scan "$TMP/vuship" >/dev/null || {
  echo "LỖI: phát hiện token/mật khẩu trong nội dung gói — chạy: python3 $ROOT/engine/ap.py security scan $ROOT"; exit 1; }

rm -f "$ZIP"
(cd "$TMP" && zip -qr "$ZIP" vuship)
echo "$ZIP"
