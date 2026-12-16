#!/usr/bin/env bash
# Chép skill từ bản Vubuild gốc (thư mục vubuild cạnh vuship) vào vuship/vubuild/skills.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SRC="${1:-$ROOT/../vubuild}"
[ -d "$SRC/skills" ] || { echo "LỖI: không thấy $SRC/skills"; exit 1; }
rsync -a --delete --exclude '.DS_Store' "$SRC/skills/" "$ROOT/vubuild/skills/"
mkdir -p "$ROOT/vubuild/scripts" && cp "$SRC/scripts/sync-google-skills.sh" "$ROOT/vubuild/scripts/" 2>/dev/null || true
echo "Đã đồng bộ $(ls "$ROOT/vubuild/skills" | wc -l | tr -d ' ') skill từ $SRC"
