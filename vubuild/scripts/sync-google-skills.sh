#!/usr/bin/env bash
# Tải/cập nhật skill ngoài dùng kèm vu-android: android/skills, google/skills/ads/google-mobile-ads-*,
# và ui-ux-pro-max (chỉ skill ui-ux-pro-max, không cài brand/design/slides... của repo đó)
# vào ~/.claude/vendor-skills rồi symlink từng skill vào ~/.claude/skills.
# Dùng kèm skill vu-android. Chạy lại bất cứ lúc nào để cập nhật.
set -euo pipefail

V="$HOME/.claude/vendor-skills"
S="$HOME/.claude/skills"
mkdir -p "$V" "$S"

if [ -d "$V/android-skills/.git" ]; then
  git -C "$V/android-skills" pull --ff-only --quiet
else
  git clone --depth 1 --quiet https://github.com/android/skills.git "$V/android-skills"
fi

if [ -d "$V/google-skills/.git" ]; then
  git -C "$V/google-skills" pull --ff-only --quiet
else
  git clone --depth 1 --filter=blob:none --sparse --quiet https://github.com/google/skills.git "$V/google-skills"
  git -C "$V/google-skills" sparse-checkout set skills/ads
fi

if [ -d "$V/ui-ux-pro-max/.git" ]; then
  git -C "$V/ui-ux-pro-max" pull --ff-only --quiet
else
  git clone --depth 1 --quiet https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git "$V/ui-ux-pro-max"
fi

# Gỡ link hỏng (skill đã bị xoá khỏi repo gốc)
find "$S" -maxdepth 1 -type l -lname "$V/*" ! -exec test -e {} \; -print -delete

n=0
while IFS= read -r f; do
  d="$(dirname "$f")"; b="$(basename "$d")"
  if [ -e "$S/$b" ] && [ "$(readlink "$S/$b")" != "$d" ]; then
    echo "Bỏ qua $b: đã có skill khác cùng tên trong $S"; continue
  fi
  ln -sfn "$d" "$S/$b"; n=$((n+1))
done < <(find "$V/android-skills" "$V"/google-skills/skills/ads/google-mobile-ads-* "$V/ui-ux-pro-max/.claude/skills/ui-ux-pro-max" -name SKILL.md -not -path '*/.git/*')

echo "Đã link $n skill. android/skills @ $(git -C "$V/android-skills" log -1 --format=%h), google/skills @ $(git -C "$V/google-skills" log -1 --format=%h), ui-ux-pro-max @ $(git -C "$V/ui-ux-pro-max" log -1 --format=%h)"
echo "Mở phiên Claude Code mới để dùng."
