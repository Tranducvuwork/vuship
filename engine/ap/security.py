"""Bảo mật dự án: quét bí mật (file, staged, lịch sử git), git hook chặn commit lộ bí mật, kiểm tra quyền file cấu hình.
Không bao giờ in nguyên giá trị bí mật — chỉ in dạng che."""
from __future__ import annotations

import os
import re
import stat
import subprocess
from fnmatch import fnmatch
from pathlib import Path
from typing import Any

from .common import ENV_FILE, PROFILE_FILE, PROJECT_ROOT, VUSHIP_CONFIG

ALLOW = "vuship:allow-secret"
HOOK_MARK = "# vuship-secret-guard"
MAX_BYTES = 2 * 1024 * 1024
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", "vendor"}
PATTERNS = [
    ("private_key", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----")),
    ("facebook_token", re.compile(r"\bEAA[A-Za-z0-9]{30,}")),
    ("google_access_token", re.compile(r"\bya29\.[0-9A-Za-z_\-]{20,}")),
    ("google_refresh_token", re.compile(r"\b1//0[0-9A-Za-z_\-]{30,}")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,}")),
    ("anthropic_key", re.compile(r"\bsk-ant-[A-Za-z0-9_\-]{30,}")),
    ("openai_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_\-]{32,}")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("slack_token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("telegram_bot_token", re.compile(r"\b\d{8,10}:AA[A-Za-z0-9_\-]{33}\b")),
    ("wp_app_password", re.compile(r"WP_APP_PASSWORD\s*=\s*['\"]?[A-Za-z0-9]{4}(?: ?[A-Za-z0-9]{4}){5}")),
    ("gan_gia_tri_bi_mat", re.compile(
        r"\b[A-Z0-9_]*(?:TOKEN|SECRET|PASSWORD|API_KEY|PRIVATE_KEY)\s*[=:]\s*['\"]?([A-Za-z0-9_\-./+=]{16,})")),
]
SECRET_FILES = (".env", ".env.*", "*.env", "token.json", "client_secret*.json", "credentials.json",
                "service-account*.json", "*.pem", "*.p12", "*.key", "id_rsa*", "id_ed25519*")
SAFE_FILES = (".env.example", ".env.sample", ".env.template", "*.env.example", "*.pub")
GITIGNORE_LINES = (".env", ".env.*", "!.env.example", "*.env", "token.json", "client_secret*.json",
                   "credentials.json", "*.pem", "*.key")


def _mask(s: str) -> str:
    return (s[:4] + "…" + f"({len(s)} ký tự)") if len(s) > 4 else "…"


def _bad_name(rel: str) -> bool:
    name = rel.rsplit("/", 1)[-1]
    return any(fnmatch(name, p) for p in SECRET_FILES) and not any(fnmatch(name, p) for p in SAFE_FILES)


def scan_text(rel: str, text: str) -> list[dict[str, Any]]:
    hits = []
    for no, line in enumerate(text.splitlines(), 1):
        if ALLOW in line:
            continue
        for kind, rx in PATTERNS:
            m = rx.search(line)
            if m:
                hits.append({"file": rel, "line": no, "loai": kind, "trich": _mask(m.group(m.lastindex or 0))})
                break
    return hits


def _git(root: Path, *args: str, binary: bool = False) -> Any:
    r = subprocess.run(["git", *args], cwd=root, capture_output=True)
    if r.returncode != 0:
        return None
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def _is_text(data: bytes) -> bool:
    return b"\x00" not in data[:8192]


def _files(root: Path) -> list[str]:
    listed = _git(root, "ls-files", "-co", "--exclude-standard", "-z")
    if listed is not None:
        return [f for f in listed.split("\0") if f]
    out = []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        out += [str(Path(d, f).relative_to(root)) for f in files]
    return out


def scan(root: Path, mode: str = "files") -> list[dict[str, Any]]:
    root = Path(root)
    hits: list[dict[str, Any]] = []
    if mode == "staged":
        names = (_git(root, "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z") or "").split("\0")
        for rel in filter(None, names):
            if _bad_name(rel):
                hits.append({"file": rel, "line": 0, "loai": "file_bi_mat", "trich": "không được commit file này"})
                continue
            data = _git(root, "show", f":{rel}", binary=True) or b""
            if len(data) <= MAX_BYTES and _is_text(data):
                hits += scan_text(rel, data.decode("utf-8", "replace"))
        return hits
    if mode == "history":
        log = _git(root, "log", "-p", "--all", "--no-color", "-U0") or ""
        rel = "?"
        seen = set()
        for line in log.splitlines():
            if line.startswith("+++ "):
                rel = line[6:] if line.startswith("+++ b/") else rel
            elif line.startswith("diff --git "):
                parts = line.split(" b/", 1)
                rel = parts[1] if len(parts) == 2 else rel
                if _bad_name(rel) and rel not in seen:
                    seen.add(rel)
                    hits.append({"file": rel, "line": 0, "loai": "file_bi_mat", "trich": "từng được commit"})
            elif line.startswith("+") and not line.startswith("+++"):
                for h in scan_text(rel, line[1:]):
                    key = (h["file"], h["loai"], h["trich"])
                    if key not in seen:
                        seen.add(key)
                        hits.append({**h, "line": 0})
        return hits
    for rel in sorted(_files(root)):
        p = root / rel
        if _bad_name(rel):
            hits.append({"file": rel, "line": 0, "loai": "file_bi_mat", "trich": "nên nằm ngoài dự án hoặc trong .gitignore"})
            continue
        if not p.is_file() or p.stat().st_size > MAX_BYTES:
            continue
        data = p.read_bytes()
        if _is_text(data):
            hits += scan_text(rel, data.decode("utf-8", "replace"))
    return hits


HOOK = f"""#!/bin/sh
{HOOK_MARK} — chặn commit có token/mật khẩu. Gỡ: xoá file này.
AP="${{VUSHIP_AP:-$HOME/.vuship/engine/ap.py}}"
if [ ! -f "$AP" ]; then
  echo "vuship: không thấy $AP — bỏ qua quét bí mật" >&2
  exit 0
fi
python3 "$AP" security scan --staged --quiet || {{
  echo "vuship: ĐÃ CHẶN commit vì có bí mật ở trên. Gỡ giá trị ra (để trong ~/.config/vuship/), rồi commit lại." >&2
  exit 1
}}
"""


def install_hook(root: Path, force: bool = False) -> dict[str, Any]:
    gitdir = _git(Path(root), "rev-parse", "--git-dir")
    if gitdir is None:
        raise RuntimeError("Thư mục này chưa phải repo git (git init trước)")
    hook = (Path(root) / gitdir.strip() / "hooks" / "pre-commit").resolve()
    if hook.exists() and HOOK_MARK not in hook.read_text(errors="replace") and not force:
        raise RuntimeError(f"Đã có hook khác ở {hook} — không ghi đè. Thêm dòng sau vào hook đó: "
                           "python3 ~/.vuship/engine/ap.py security scan --staged --quiet || exit 1")
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(HOOK)
    hook.chmod(0o755)
    return {"hook": str(hook)}


def _mode(p: Path) -> int:
    return stat.S_IMODE(p.stat().st_mode)


def permission_warnings() -> list[str]:
    warn = []
    if ENV_FILE.exists() and _mode(ENV_FILE) & 0o077:
        warn.append(f"{ENV_FILE} đang mở quyền {oct(_mode(ENV_FILE))} — phải là 600 (chạy `ap security check --fix`)")
    if VUSHIP_CONFIG.exists() and _mode(VUSHIP_CONFIG) & 0o077:
        warn.append(f"{VUSHIP_CONFIG} đang mở quyền {oct(_mode(VUSHIP_CONFIG))} — nên là 700")
    if ENV_FILE.exists() and PROJECT_ROOT in ENV_FILE.resolve().parents:
        warn.append(f"{ENV_FILE} nằm trong thư mục dự án — chuyển ra ~/.config/vuship/")
    return warn


def check(root: Path, fix: bool) -> dict[str, Any]:
    root = Path(root)
    rep: dict[str, Any] = {"du_an": str(root), "profile": str(PROFILE_FILE) if PROFILE_FILE else None}
    if fix:
        if ENV_FILE.exists():
            os.chmod(ENV_FILE, 0o600)
        if VUSHIP_CONFIG.exists():
            os.chmod(VUSHIP_CONFIG, 0o700)
    rep["quyen_file"] = permission_warnings() or "OK"
    gi = root / ".gitignore"
    have = set(gi.read_text().splitlines()) if gi.exists() else set()
    missing = [x for x in GITIGNORE_LINES if x not in have]
    if missing and fix:
        with gi.open("a") as f:
            f.write(("\n" if have else "") + "# vuship: không commit bí mật\n" + "\n".join(missing) + "\n")
        missing = []
    rep["gitignore_thieu"] = missing
    is_git = _git(root, "rev-parse", "--git-dir") is not None
    hook_ok = False
    if is_git:
        gitdir = _git(root, "rev-parse", "--git-dir").strip()
        hp = root / gitdir / "hooks" / "pre-commit"
        hook_ok = hp.exists() and HOOK_MARK in hp.read_text(errors="replace")
        if not hook_ok and fix:
            try:
                install_hook(root)
                hook_ok = True
            except RuntimeError as e:
                rep["hook_loi"] = str(e)
    rep["hook"] = hook_ok
    rep["phat_hien_trong_file"] = scan(root)
    if PROFILE_FILE:
        rep["phat_hien_trong_vuship_json"] = scan_text(PROFILE_FILE.name, PROFILE_FILE.read_text())
    rep["ket_qua"] = "ĐẠT" if not (rep["phat_hien_trong_file"] or missing or rep["quyen_file"] != "OK"
                                   or rep.get("phat_hien_trong_vuship_json") or (is_git and not hook_ok)) else "CẦN SỬA"
    return rep
