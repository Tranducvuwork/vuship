"""Cổng kiểm tra tự động cho một gói nội dung. Lỗi (loi) chặn đăng; cảnh báo (canh_bao) chỉ nhắc."""
from __future__ import annotations

import re
from datetime import timedelta
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

from .common import LEGACY_DIR, PROJECT_ROOT, VUSHIP_CONFIG, image_size, now, parse_time

SKILL_DIR = Path(__file__).resolve().parents[2]
PLACEHOLDER = re.compile(r"\bTODO\b|lorem ipsum|\bxxx+\b|\{\{|\}\}|\[(?:chèn|insert|ảnh|image|link)[^\]]*\]", re.I)
MONEY = re.compile(
    r"(?:(?:US)?\$|€|¥|£)\s?\d[\d.,]*(?:\s?(?:k|K|triệu|tr))?"
    r"|\d[\d.,]*\s?(?:k|K|tr|triệu|nghìn|ngàn)?\s?(?:đồng|đ|vnđ|vnd|VNĐ|VND|usd|USD|eur|EUR|元|人民币|美元|越南盾)(?![a-zA-Z])"
    r"|\d[\d.,]*\s?(?:triệu|tr)(?![a-zA-Zà-ỹ])", re.I)


class _Html(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.tags: dict[str, int] = {}
        self.imgs: list[dict[str, str]] = []
        self.links: list[str] = []
        self.text: list[str] = []

    def handle_starttag(self, tag, attrs):
        self.tags[tag] = self.tags.get(tag, 0) + 1
        a = {k: v or "" for k, v in attrs}
        if tag == "img":
            self.imgs.append(a)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])

    def handle_data(self, data):
        self.text.append(data)


def _norm_money(s: str) -> str:
    return re.sub(r"[\s.,]", "", s.lower())


def banned_words() -> list[str]:
    words: list[str] = []
    for p in (SKILL_DIR / "templates" / "banned-words.txt", VUSHIP_CONFIG / "banned-words.txt",
              LEGACY_DIR / "banned-words.txt", PROJECT_ROOT / "vuship-banned-words.txt"):
        if p.exists():
            words += [w.strip() for w in p.read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
    return words


def check(d: Path, pkg: dict[str, Any], env: dict[str, str]) -> dict[str, Any]:
    err: list[str] = []
    warn: list[str] = []
    langs = pkg.get("langs") or []
    channels = pkg.get("channels") or []
    facts_file = d / "facts.json"
    facts_text = ""
    if facts_file.exists():
        import json
        facts = json.loads(facts_file.read_text(encoding="utf-8")).get("facts", [])
        facts_text = _norm_money(" ".join(f.get("text", "") for f in facts if f.get("approved", True)))
    bw = banned_words()
    site = (env.get("WP_URL") or "").rstrip("/").split("//")[-1]
    t_now = now(env)

    def txt_checks(where: str, text: str) -> None:
        if PLACEHOLDER.search(text):
            err.append(f"{where}: còn chỗ giữ chỗ/TODO ({PLACEHOLDER.search(text).group(0)!r})")
        low = text.lower()
        for w in bw:
            if w.lower() in low:
                err.append(f"{where}: có từ cấm/cam kết quá mức {w!r}")
        for m in MONEY.finditer(text):
            if _norm_money(m.group(0)) not in facts_text:
                err.append(f"{where}: giá/số tiền {m.group(0)!r} chưa có trong facts.json (đã duyệt)")

    def f(rel: str | None, where: str) -> Path | None:
        if not rel:
            err.append(f"{where}: thiếu đường dẫn file")
            return None
        p = d / rel
        if not p.exists():
            err.append(f"{where}: không thấy file {rel}")
            return None
        return p

    web_when = None
    # ---------- WEB ----------
    if "web" in channels:
        web = pkg.get("web") or {}
        items = web.get("items") or {}
        if web.get("when"):
            web_when = parse_time(web["when"], env)
            if web_when < t_now + timedelta(minutes=5):
                warn.append(f"web.when {web['when']} đã qua/quá sát → bài sẽ đăng ngay khi publish")
        fi = f(web.get("featured_image"), "web.featured_image")
        if fi:
            sz = image_size(fi)
            if sz and sz[0] < 1200:
                warn.append(f"Ảnh đại diện rộng {sz[0]}px (<1200px) — hero sẽ mờ")
        for lang in langs:
            it = items.get(lang)
            w = f"web[{lang}]"
            if not it:
                err.append(f"{w}: thiếu bản ngôn ngữ này")
                continue
            title = it.get("title", "")
            if not title:
                err.append(f"{w}: thiếu title")
            slug = it.get("slug", "")
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug or "") or len(slug) > 75:
                err.append(f"{w}: slug {slug!r} phải là chữ thường không dấu, gạch nối, ≤75 ký tự")
            if not (web.get("featured_alt") or {}).get(lang):
                err.append(f"{w}: thiếu alt cho ảnh đại diện (web.featured_alt.{lang})")
            seo = it.get("seo") or {}
            st, sd, kw = seo.get("title", ""), seo.get("description", ""), seo.get("focus_keyword", "")
            if not st or not sd:
                err.append(f"{w}: thiếu seo.title / seo.description")
            if len(st) > 65:
                warn.append(f"{w}: seo.title dài {len(st)} ký tự (nên ≤60)")
            if sd and not (70 if lang == "zh" else 120) <= len(sd) <= 160:
                warn.append(f"{w}: seo.description {len(sd)} ký tự (nên 120–160; tiếng Trung 70–160)")
            if not kw:
                warn.append(f"{w}: thiếu seo.focus_keyword")
            elif kw.lower() not in (title + st).lower():
                warn.append(f"{w}: từ khoá chính {kw!r} không có trong tiêu đề")
            p = f(it.get("content_file"), f"{w}.content_file")
            if not p:
                continue
            html = p.read_text(encoding="utf-8")
            h = _Html()
            h.feed(html)
            plain = " ".join(h.text)
            if h.tags.get("script") or h.tags.get("iframe") and "youtube" not in html:
                err.append(f"{w}: nội dung có <script>/<iframe> lạ")
            if h.tags.get("h1"):
                warn.append(f"{w}: không dùng <h1> trong thân bài (theme đã in tiêu đề là H1)")
            if h.tags.get("h2", 0) < 2:
                warn.append(f"{w}: nên có ≥2 mục <h2>")
            length = len(re.sub(r"\s", "", plain)) if lang == "zh" else len(plain.split())
            if length < (1200 if lang == "zh" else 600):
                warn.append(f"{w}: bài ngắn ({length} {'ký tự' if lang == 'zh' else 'từ'})")
            for img in h.imgs:
                if not img.get("alt", "").strip():
                    err.append(f"{w}: ảnh {img.get('src', '?')} thiếu alt")
                src = img.get("src", "")
                if src and not src.startswith(("http://", "https://", "data:")) and not (d / src).exists():
                    err.append(f"{w}: ảnh {src} không tồn tại trong gói")
            if site and not any(site in l or l.startswith("/") for l in h.links):
                warn.append(f"{w}: chưa có liên kết nội bộ tới {site} (trang sản phẩm / liên hệ)")
            txt_checks(w, title + "\n" + it.get("excerpt", "") + "\n" + st + "\n" + sd + "\n" + plain)

    # ---------- FACEBOOK ----------
    if "fb" in channels:
        posts = (pkg.get("fb") or {}).get("posts") or []
        if not posts:
            err.append("fb: kênh fb bật nhưng chưa có bài (fb.posts)")
        for i, post in enumerate(posts):
            w = f"fb[{i}]"
            p = f(post.get("message_file"), f"{w}.message_file")
            if p:
                msg = p.read_text(encoding="utf-8").strip()
                if len(msg) > 2000:
                    warn.append(f"{w}: bài dài {len(msg)} ký tự")
                txt_checks(w, msg)
            if post.get("image"):
                f(post["image"], f"{w}.image")
            link = post.get("link", "")
            if link.startswith("web:") and (link[4:] not in langs or "web" not in channels):
                err.append(f"{w}: link {link} trỏ tới bản web không có trong gói")
            if post.get("when"):
                t = parse_time(post["when"], env)
                if web_when and link.startswith("web:") and t < web_when + timedelta(minutes=5):
                    err.append(f"{w}: giờ đăng FB sớm hơn giờ lên web → link sẽ 404")
                if t > t_now + timedelta(days=30):
                    err.append(f"{w}: Facebook chỉ cho hẹn giờ tối đa 30 ngày")

    # ---------- YOUTUBE ----------
    if "yt" in channels:
        vids = (pkg.get("yt") or {}).get("videos") or []
        if not vids:
            err.append("yt: kênh yt bật nhưng chưa có video (yt.videos)")
        for i, v in enumerate(vids):
            w = f"yt[{i}]"
            f(v.get("file"), f"{w}.file")
            title = v.get("title", "")
            desc = (d / v["description_file"]).read_text(encoding="utf-8") if v.get("description_file") and (d / v["description_file"]).exists() else v.get("description", "")
            if not title or len(title) > 100:
                err.append(f"{w}: title rỗng hoặc >100 ký tự")
            if len(desc) > 5000:
                err.append(f"{w}: mô tả >5000 ký tự")
            if re.search(r"[<>]", title + desc):
                err.append(f"{w}: YouTube không nhận ký tự < > trong tiêu đề/mô tả")
            if len(",".join(v.get("tags") or [])) > 450:
                err.append(f"{w}: tổng tags quá 450 ký tự")
            if v.get("thumbnail"):
                tp = f(v["thumbnail"], f"{w}.thumbnail")
                if tp:
                    if tp.stat().st_size > 2 * 1024 * 1024:
                        err.append(f"{w}: thumbnail >2MB")
                    sz = image_size(tp)
                    if sz and abs(sz[0] / sz[1] - 16 / 9) > 0.02:
                        warn.append(f"{w}: thumbnail {sz[0]}x{sz[1]} không phải 16:9 (chuẩn 1280x720)")
            else:
                warn.append(f"{w}: chưa có thumbnail")
            if v.get("publish_at") and parse_time(v["publish_at"], env) < t_now + timedelta(minutes=15):
                err.append(f"{w}: publish_at phải ở tương lai > 15 phút")
            txt_checks(w, title + "\n" + desc)

    return {"ket_qua": "ĐẠT" if not err else "CHƯA ĐẠT", "loi": err, "canh_bao": warn}
