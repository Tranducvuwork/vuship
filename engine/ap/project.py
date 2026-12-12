"""Tạo hồ sơ dự án vuship.json + file bí mật ~/.config/vuship/<name>.env (chmod 600)."""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Any

from .common import PROFILE_NAME, VUSHIP_CONFIG, ApError, write_json

ENV_TEMPLATE = """# ~/.config/vuship/{name}.env — chmod 600, KHÔNG commit, KHÔNG gửi qua chat
# Hướng dẫn lấy từng giá trị: ~/.vuship/templates/setup.md

# --- WordPress (Users → Profile → Application Passwords, tài khoản Editor) ---
WP_URL={site_url}
WP_USER=
WP_APP_PASSWORD=

# --- Facebook Page ---
FB_PAGE_ID=
FB_PAGE_ACCESS_TOKEN=
FB_GRAPH_VERSION=v24.0

# --- YouTube: client_secret.json + token.json đặt trong ~/.config/vuship/{name}/youtube/ ---
# YT_SECRETS_DIR=

AP_TZ_OFFSET=+07:00
"""


def init(root: Path, *, name: str, brand: str | None, site_url: str, langs: list[str], channels: list[str],
         post_type: str) -> dict[str, Any]:
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,40}", name):
        raise ApError("--name chỉ gồm chữ thường không dấu, số, gạch nối (VD: mekatrip, shop-abc)")
    prof_file = Path(root) / PROFILE_NAME
    if prof_file.exists():
        raise ApError(f"Đã có {prof_file} — sửa trực tiếp file đó")
    profile = {
        "name": name,
        "brand": brand or name,
        "site_url": site_url.rstrip("/"),
        "langs": langs or ["vi"],
        "channels": channels or ["web", "fb", "yt"],
        "post_type": post_type,
        "rest_bases": {},
        "timezone": "+07:00",
        "voice": "Thân thiện, rõ ràng, đáng tin; xưng 'mình' – gọi 'bạn'.",
        "audience": "",
        "cta": {"label": "Liên hệ ngay", "url": site_url.rstrip("/") + "/lien-he/" if site_url else ""},
        "hashtags": [f"#{(brand or name).replace(' ', '')}"],
        "colors": {"primary": "#173f42", "accent": "#e7b866", "soft": "#f8f5ee"},
        "yt_category": "22",
        "schedule": {"web": "08:00 thứ Ba, thứ Năm", "fb": "11:30, 20:00", "yt": "19:00 thứ Sáu", "shorts": "12:00"},
    }
    write_json(prof_file, profile)
    VUSHIP_CONFIG.mkdir(parents=True, exist_ok=True)
    os.chmod(VUSHIP_CONFIG, 0o700)
    env_file = VUSHIP_CONFIG / f"{name}.env"
    created = not env_file.exists()
    if created:
        env_file.write_text(ENV_TEMPLATE.format(name=name, site_url=profile["site_url"]), encoding="utf-8")
    os.chmod(env_file, 0o600)
    (VUSHIP_CONFIG / name / "youtube").mkdir(parents=True, exist_ok=True)
    return {"profile_file": str(prof_file), "env_file": str(env_file), "env_moi_tao": created,
            "viec_tiep": f"Điền {env_file} theo ~/.vuship/templates/setup.md rồi chạy `ap doctor`"}
