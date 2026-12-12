"""Gói nội dung: init → (AI viết) → check → approve (khoá hash) → publish (hẹn giờ native) → report."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from . import qa
from .common import PROFILE, ApError, now, parse_time, read_json, slugify, write_json

VOLATILE = ("gates", "results", "log")


def pkg_path(d: Path) -> Path:
    p = Path(d) / "package.json"
    if not p.exists():
        raise ApError(f"Không thấy {p} — tạo gói bằng `ap pack init`")
    return p


def load(d: Path) -> dict[str, Any]:
    return read_json(pkg_path(d))


def save(d: Path, pkg: dict[str, Any]) -> None:
    write_json(Path(d) / "package.json", pkg)


def log(pkg: dict[str, Any], event: str, **kw: Any) -> None:
    pkg.setdefault("log", []).append({"at": now().isoformat(timespec="seconds"), "event": event, **kw})


def init(topic: str, *, root: Path, langs: list[str], channels: list[str], post_type: str, when: str | None,
         env: dict[str, str]) -> Path:
    slug = slugify(topic, 50)
    d = Path(root) / "content" / f"{now(env):%Y-%m-%d}-{slug}"
    if (d / "package.json").exists():
        raise ApError(f"Gói đã tồn tại: {d}")
    for sub in ("web", "images", "fb", "yt", "research"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    pkg: dict[str, Any] = {
        "version": 1, "topic": topic, "slug": slug, "created": now(env).isoformat(timespec="seconds"),
        "langs": langs, "channels": channels,
        "web": {"post_type": post_type, "when": when, "featured_image": "images/featured.webp",
                "featured_alt": {l: "" for l in langs}, "terms": {},
                "items": {l: {"title": "", "slug": "", "excerpt": "", "content_file": f"web/{l}.html",
                              "seo": {"title": "", "description": "", "focus_keyword": ""}} for l in langs}},
        "fb": {"posts": []}, "yt": {"videos": []},
        "gates": {}, "results": {}, "log": [],
    }
    if "fb" not in channels:
        pkg.pop("fb")
    if "yt" not in channels:
        pkg.pop("yt")
    save(d, pkg)
    write_json(d / "facts.json", {"facts": [], "_huong_dan": "Mỗi giá/thời lượng/lịch trình/chính sách dùng trong bài phải có ở đây, kèm nguồn; approved=true sau khi người dùng xác nhận."})
    (d / "brief.md").write_text(f"# Brief: {topic}\n\nTRẠNG THÁI: CHƯA DUYỆT ĐỀ TÀI\n\n- Mục tiêu:\n- Người đọc:\n- Từ khoá chính:\n- Góc tiếp cận:\n- CTA:\n", encoding="utf-8")
    return d


def content_hash(d: Path, pkg: dict[str, Any]) -> str:
    h = hashlib.sha256()
    stable = {k: v for k, v in pkg.items() if k not in VOLATILE}
    h.update(json.dumps(stable, sort_keys=True, ensure_ascii=False).encode())
    for p in sorted(Path(d).rglob("*")):
        rel = p.relative_to(d).as_posix()
        if p.is_file() and rel != "package.json" and not rel.startswith(("research/", "reports/")):
            h.update(rel.encode())
            h.update(p.read_bytes())
    return h.hexdigest()[:16]


def approve(d: Path, gate: str, *, by: str, note: str, env: dict[str, str]) -> dict[str, Any]:
    pkg = load(d)
    if gate == "package":
        res = qa.check(Path(d), pkg, env)
        if res["ket_qua"] != "ĐẠT":
            raise ApError("Chưa thể duyệt gói: `ap pack check` còn lỗi:\n- " + "\n- ".join(res["loi"]))
    if gate not in ("topic", "package"):
        raise ApError("Cổng duyệt chỉ có: topic | package")
    entry = {"at": now(env).isoformat(timespec="seconds"), "by": by, "note": note}
    if gate == "package":
        entry["hash"] = content_hash(Path(d), pkg)
    pkg.setdefault("gates", {})[gate] = entry
    log(pkg, f"approve:{gate}", by=by)
    save(d, pkg)
    return entry


def _rewrite_images(html: str, d: Path, wp: Any, pkg: dict[str, Any], lang: str) -> str:
    media = pkg.setdefault("results", {}).setdefault("media", {})

    def rep(m: re.Match[str]) -> str:
        src = m.group(2)
        if src.startswith(("http://", "https://", "data:")):
            return m.group(0)
        if src not in media:
            alt = re.search(r'alt="([^"]*)"', m.group(0))
            media[src] = wp.media(d / src, alt=alt.group(1) if alt else "", lang=lang)
        return m.group(1) + media[src]["url"] + m.group(3)

    return re.sub(r'(<img[^>]*?\ssrc=")([^"]+)(")', rep, html)


def publish(d: Path, *, env: dict[str, str], only: list[str] | None, dry_run: bool) -> dict[str, Any]:
    d = Path(d)
    pkg = load(d)
    gate = (pkg.get("gates") or {}).get("package")
    if not gate:
        raise ApError("Gói CHƯA được duyệt (cổng 🛑 package). Trình gói cho người dùng rồi chạy `ap pack approve DIR package`.")
    cur = content_hash(d, pkg)
    if gate.get("hash") != cur:
        raise ApError(f"Gói đã thay đổi sau khi duyệt (hash {gate.get('hash')} → {cur}). Trình lại và duyệt lại.")
    res = qa.check(d, pkg, env)
    if res["ket_qua"] != "ĐẠT":
        raise ApError("Kiểm tra không đạt:\n- " + "\n- ".join(res["loi"]))
    chans = [c for c in pkg["channels"] if not only or c in only]
    plan: list[str] = []
    results = pkg.setdefault("results", {})
    done: dict[str, Any] = {}

    # ---------- WEB ----------
    if "web" in chans:
        web = pkg["web"]
        when = web.get("when")
        future = bool(when) and parse_time(when, env) > now(env)
        status = "future" if future else "publish"
        plan.append(f"web: {len(pkg['langs'])} bài {web['post_type']} → {status} {when or 'ngay'}")
        if not dry_run:
            from .wp import WP
            wp = WP(env)
            media = results.setdefault("media", {})
            fi = web["featured_image"]
            if fi not in media:
                media[fi] = wp.media(d / fi, alt=web["featured_alt"][pkg["langs"][0]], title=pkg["topic"])
            save(d, pkg)
            rweb = results.setdefault("web", {})
            for lang in pkg["langs"]:
                it = web["items"][lang]
                html = _rewrite_images((d / it["content_file"]).read_text(encoding="utf-8"), d, wp, pkg, lang)
                post = {**{k: it.get(k) for k in ("title", "slug", "excerpt", "seo")}, "content": html,
                        "status": status, "date": when if future else None, "lang": lang,
                        "featured_media": media[fi]["id"], "terms": web.get("terms") or {},
                        "id": (rweb.get(lang) or {}).get("id")}
                rweb[lang] = wp.upsert(web["post_type"], post)
                save(d, pkg)
            if len(pkg["langs"]) > 1:
                try:
                    results["web_translations"] = wp.link_translations({l: rweb[l]["id"] for l in pkg["langs"]})
                except Exception as e:  # cầu nối chưa cài → vẫn chạy tiếp, báo lại
                    results["web_translations"] = {"loi": str(e)}
            done["web"] = rweb
            log(pkg, "publish:web", status=status)
            save(d, pkg)

    # ---------- FACEBOOK ----------
    if "fb" in chans:
        posts = pkg["fb"]["posts"]
        plan += [f"fb[{i}]: {p.get('lang', '')} hẹn {p.get('when') or 'ngay'}" for i, p in enumerate(posts)]
        if not dry_run:
            from .fb import FB
            fb = FB(env)
            rfb = results.setdefault("fb", {})
            for i, p in enumerate(posts):
                if str(i) in rfb and rfb[str(i)].get("id"):
                    continue
                link = p.get("link")
                if link and link.startswith("web:"):
                    link = (results.get("web") or {}).get(link[4:], {}).get("link")
                    if not link:
                        raise ApError(f"fb[{i}]: chưa có link web (đăng web trước hoặc bỏ --only)")
                rfb[str(i)] = fb.publish(message=(d / p["message_file"]).read_text(encoding="utf-8").strip(),
                                         link=link, image=str(d / p["image"]) if p.get("image") else None,
                                         video=str(d / p["video"]) if p.get("video") else None, when=p.get("when"))
                save(d, pkg)
            done["fb"] = rfb
            log(pkg, "publish:fb")
            save(d, pkg)

    # ---------- YOUTUBE ----------
    if "yt" in chans:
        vids = pkg["yt"]["videos"]
        plan += [f"yt[{i}]: {v.get('title', '')[:50]} publishAt {v.get('publish_at') or 'private'}" for i, v in enumerate(vids)]
        if not dry_run:
            from .yt import YT
            yt = YT(env)
            ryt = results.setdefault("yt", {})
            for i, v in enumerate(vids):
                if str(i) in ryt and ryt[str(i)].get("id"):
                    continue
                desc = (d / v["description_file"]).read_text(encoding="utf-8") if v.get("description_file") else v.get("description", "")
                for lang, r in (results.get("web") or {}).items():
                    desc = desc.replace(f"{{web:{lang}}}", r.get("link", ""))
                ryt[str(i)] = yt.upload(file=str(d / v["file"]), title=v["title"], description=desc,
                                        tags=v.get("tags"), category=str(v.get("category") or PROFILE.get("yt_category", "22")),
                                        privacy=v.get("privacy", "private"), publish_at=v.get("publish_at"),
                                        lang=v.get("lang"), thumbnail=str(d / v["thumbnail"]) if v.get("thumbnail") else None,
                                        playlist=v.get("playlist"))
                save(d, pkg)
            done["yt"] = ryt
            log(pkg, "publish:yt")
            save(d, pkg)

    return {"dry_run": dry_run, "ke_hoach": plan, "ket_qua": done, "canh_bao": res["canh_bao"]}


def status(d: Path, env: dict[str, str]) -> dict[str, Any]:
    pkg = load(d)
    gate = (pkg.get("gates") or {}).get("package")
    changed = bool(gate) and gate.get("hash") != content_hash(Path(d), pkg)
    return {"topic": pkg["topic"], "langs": pkg["langs"], "channels": pkg["channels"],
            "duyet_de_tai": bool((pkg.get("gates") or {}).get("topic")), "duyet_goi": bool(gate) and not changed,
            "doi_sau_duyet": changed, "results": pkg.get("results", {})}


def list_all(root: Path) -> list[dict[str, Any]]:
    rows = []
    for p in sorted((Path(root) / "content").glob("*/package.json")):
        pkg = read_json(p)
        g = pkg.get("gates") or {}
        r = pkg.get("results") or {}
        rows.append({"dir": str(p.parent), "topic": pkg.get("topic"),
                     "trang_thai": "đã đăng/hẹn" if r.get("web") or r.get("fb") or r.get("yt") else
                     "đã duyệt" if g.get("package") else "duyệt đề tài" if g.get("topic") else "nháp",
                     "web_when": (pkg.get("web") or {}).get("when")})
    return rows


def report(d: Path, env: dict[str, str]) -> dict[str, Any]:
    """Thu số liệu sau đăng: FB (reactions/comments/shares), YT (views/likes/comments)."""
    d = Path(d)
    pkg = load(d)
    r = pkg.get("results") or {}
    out: dict[str, Any] = {"at": now(env).isoformat(timespec="seconds"), "web": {l: v.get("link") for l, v in (r.get("web") or {}).items()}}
    if r.get("fb"):
        from .fb import FB
        fb = FB(env)
        stats = []
        for i, p in r["fb"].items():
            try:
                stats.append({"i": i, **fb.get(p["id"], fields="permalink_url,shares,comments.summary(true).limit(0),reactions.summary(true).limit(0)")})
            except ApError as e:
                stats.append({"i": i, "loi": str(e)})
        out["fb"] = stats
    if r.get("yt"):
        from .yt import YT, API
        yt = YT(env)
        ids = ",".join(v["id"] for v in r["yt"].values())
        v = yt.call("GET", f"{API}/videos", {"part": "statistics,status", "id": ids})[2]
        out["yt"] = [{"id": x["id"], **x["statistics"], "privacy": x["status"]["privacyStatus"]} for x in v.get("items", [])]
    (d / "reports").mkdir(exist_ok=True)
    write_json(d / "reports" / f"{now(env):%Y%m%d-%H%M}.json", out)
    return out
