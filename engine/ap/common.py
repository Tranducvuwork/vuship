"""Tiện ích dùng chung: đọc cấu hình, gọi HTTP, in JSON, xử lý thời gian.

Chỉ dùng thư viện chuẩn Python (3.9+). Không bao giờ in giá trị bí mật.
"""
from __future__ import annotations

import json
import mimetypes
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SECRET_KEYS = ("TOKEN", "SECRET", "PASSWORD", "KEY")
PROFILE_NAME = "vuship.json"
VUSHIP_CONFIG = Path.home() / ".config" / "vuship"
LEGACY_DIR = Path.home() / ".config" / "content-autopilot"


def find_profile(start: Path | None = None) -> Path | None:
    """vuship.json: VUSHIP_PROJECT (file hoặc thư mục), hoặc tìm từ thư mục hiện tại đi lên."""
    forced = os.environ.get("VUSHIP_PROJECT")
    if forced:
        p = Path(forced).expanduser()
        p = p / PROFILE_NAME if p.is_dir() else p
        return p if p.exists() else None
    cur = (start or Path.cwd()).resolve()
    for d in (cur, *cur.parents):
        if (d / PROFILE_NAME).is_file():
            return d / PROFILE_NAME
    return None


PROFILE_FILE = find_profile()
PROFILE: dict[str, Any] = json.loads(PROFILE_FILE.read_text(encoding="utf-8")) if PROFILE_FILE else {}
PROJECT_ROOT = PROFILE_FILE.parent if PROFILE_FILE else Path.cwd()


def _config_dir() -> Path:
    if os.environ.get("AP_CONFIG_DIR"):
        return Path(os.environ["AP_CONFIG_DIR"]).expanduser()
    if PROFILE.get("name"):
        return VUSHIP_CONFIG / PROFILE["name"]
    return LEGACY_DIR


def _env_file() -> Path:
    if os.environ.get("AP_ENV_FILE"):
        return Path(os.environ["AP_ENV_FILE"]).expanduser()
    if PROFILE.get("name"):
        own = VUSHIP_CONFIG / f"{PROFILE['name']}.env"
        if own.exists() or not (LEGACY_DIR / ".env").exists():
            return own
    return LEGACY_DIR / ".env"


ENV_FILE = _env_file()
CONFIG_DIR = LEGACY_DIR if ENV_FILE.parent == LEGACY_DIR and not os.environ.get("AP_CONFIG_DIR") else _config_dir()


class ApError(Exception):
    """Lỗi có thông điệp tiếng Việt, an toàn để in ra."""


def load_env() -> dict[str, str]:
    env: dict[str, str] = {}
    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k.startswith(("AP_", "WP_", "FB_", "YT_"))})
    if PROFILE.get("timezone"):
        env.setdefault("AP_TZ_OFFSET", PROFILE["timezone"])
    if PROFILE.get("site_url"):
        env.setdefault("WP_URL", PROFILE["site_url"])
    return env


def need(env: dict[str, str], *keys: str) -> list[str]:
    missing = [k for k in keys if not env.get(k)]
    if missing:
        raise ApError(f"Thiếu cấu hình {', '.join(missing)} trong {ENV_FILE} (xem ~/.vuship/templates/setup.md)")
    return [env[k] for k in keys]


def redact(text: str, env: dict[str, str]) -> str:
    for k, v in env.items():
        if v and len(v) > 6 and any(s in k for s in SECRET_KEYS):
            text = text.replace(v, "***")
    return text


def out(obj: Any) -> None:
    print(json.dumps(obj, ensure_ascii=False, indent=2))


def http(method: str, url: str, *, headers: dict[str, str] | None = None, json_body: Any = None,
         form: dict[str, Any] | None = None, data: bytes | None = None, timeout: int = 120,
         env: dict[str, str] | None = None) -> tuple[int, dict[str, str], Any]:
    """Gọi HTTP, trả (status, headers, body đã parse JSON nếu được). Ném ApError khi >= 400."""
    hdrs = {"User-Agent": "vuship/1.0", "Accept": "application/json"}
    hdrs.update(headers or {})
    if json_body is not None:
        data = json.dumps(json_body).encode()
        hdrs["Content-Type"] = "application/json"
    elif form is not None:
        data = urllib.parse.urlencode({k: v for k, v in form.items() if v is not None}).encode()
        hdrs["Content-Type"] = "application/x-www-form-urlencoded"
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read()
            return r.status, dict(r.headers), _parse(raw)
    except urllib.error.HTTPError as e:
        body = _parse(e.read())
        msg = body if isinstance(body, str) else json.dumps(body, ensure_ascii=False)
        msg = redact(msg[:800], env or {})
        raise ApError(f"HTTP {e.code} {method} {redact(url.split('?')[0], env or {})}: {msg}") from None
    except urllib.error.URLError as e:
        raise ApError(f"Không kết nối được {url.split('?')[0]}: {e.reason}") from None


def _parse(raw: bytes) -> Any:
    try:
        return json.loads(raw.decode("utf-8")) if raw else {}
    except (ValueError, UnicodeDecodeError):
        return raw.decode("utf-8", "replace")


def multipart(fields: dict[str, Any], files: dict[str, Path]) -> tuple[bytes, str]:
    boundary = "----ap" + uuid.uuid4().hex
    parts: list[bytes] = []
    for k, v in fields.items():
        if v is None:
            continue
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    for k, p in files.items():
        ctype = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"; filename="{p.name}"\r\n'
                     f"Content-Type: {ctype}\r\n\r\n".encode() + p.read_bytes() + b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


# ---------- thời gian ----------

def tz(env: dict[str, str] | None = None) -> timezone:
    """Múi giờ mặc định Việt Nam (+07:00); đổi bằng AP_TZ_OFFSET, VD +08:00."""
    off = (env or {}).get("AP_TZ_OFFSET", "+07:00")
    m = re.fullmatch(r"([+-])(\d{2}):?(\d{2})", off)
    if not m:
        return timezone(timedelta(hours=7))
    sign = 1 if m.group(1) == "+" else -1
    return timezone(sign * timedelta(hours=int(m.group(2)), minutes=int(m.group(3))))


def parse_time(s: str, env: dict[str, str] | None = None) -> datetime:
    """Nhận '2026-12-10 09:00', '2026-12-10T09:00:00+07:00', '+2h', '+1d'."""
    s = s.strip()
    m = re.fullmatch(r"\+(\d+)([mhd])", s)
    if m:
        n, u = int(m.group(1)), m.group(2)
        delta = {"m": timedelta(minutes=n), "h": timedelta(hours=n), "d": timedelta(days=n)}[u]
        return datetime.now(tz(env)) + delta
    try:
        dt = datetime.fromisoformat(s.replace(" ", "T").replace("Z", "+00:00"))
    except ValueError:
        raise ApError(f"Thời gian không hợp lệ: {s!r} (dùng 'YYYY-MM-DD HH:MM' hoặc +2h)") from None
    return dt if dt.tzinfo else dt.replace(tzinfo=tz(env))


def now(env: dict[str, str] | None = None) -> datetime:
    return datetime.now(tz(env))


def slugify(text: str, max_len: int = 70) -> str:
    text = text.replace("đ", "d").replace("Đ", "D")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-zA-Z0-9]+", "-", text).strip("-").lower()
    return text[:max_len].strip("-") or "bai-viet"


def read_json(p: Path) -> Any:
    return json.loads(Path(p).read_text(encoding="utf-8"))


def write_json(p: Path, obj: Any) -> None:
    Path(p).write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def image_size(p: Path) -> tuple[int, int] | None:
    """Đọc kích thước PNG/JPEG/WebP/GIF không cần Pillow."""
    b = Path(p).read_bytes()[:65536]
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")
    if b[:6] in (b"GIF87a", b"GIF89a"):
        return int.from_bytes(b[6:8], "little"), int.from_bytes(b[8:10], "little")
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP":
        chunk = b[12:16]
        if chunk == b"VP8X":
            return 1 + int.from_bytes(b[24:27], "little"), 1 + int.from_bytes(b[27:30], "little")
        if chunk == b"VP8 ":
            return int.from_bytes(b[26:28], "little") & 0x3FFF, int.from_bytes(b[28:30], "little") & 0x3FFF
        if chunk == b"VP8L":
            bits = int.from_bytes(b[21:25], "little")
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    if b[:2] == b"\xff\xd8":
        data = Path(p).read_bytes()
        i = 2
        while i < len(data) - 9:
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                return int.from_bytes(data[i + 7:i + 9], "big"), int.from_bytes(data[i + 5:i + 7], "big")
            i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
    return None


def die(msg: str, code: int = 1) -> None:
    print(f"LỖI: {msg}", file=sys.stderr)
    sys.exit(code)
