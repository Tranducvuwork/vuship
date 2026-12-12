"""WordPress REST API (Application Password). Hỗ trợ Polylang + RankMath qua plugin cầu nối
wp-bridge/ap-bridge.php (namespace ap-bridge/v1)."""
from __future__ import annotations

import base64
import mimetypes
import urllib.parse
from pathlib import Path
from typing import Any

from .common import PROFILE, ApError, http, need, parse_time

POST_TYPES = {"post": "posts", "page": "pages", "product": "product", **(PROFILE.get("rest_bases") or {})}


class WP:
    def __init__(self, env: dict[str, str]):
        self.env = env
        url, user, pw = need(env, "WP_URL", "WP_USER", "WP_APP_PASSWORD")
        self.base = url.rstrip("/") + "/wp-json"
        tok = base64.b64encode(f"{user}:{pw.replace(' ', '')}".encode()).decode()
        self.h = {"Authorization": f"Basic {tok}"}

    def call(self, method: str, path: str, params: dict[str, Any] | None = None, **kw: Any) -> Any:
        url = self.base + path
        if params:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        headers = dict(self.h)
        headers.update(kw.pop("headers", {}))
        return http(method, url, headers=headers, env=self.env, **kw)[2]

    # ---------- đọc ----------
    def status(self) -> dict[str, Any]:
        root = http("GET", self.base + "/", env=self.env)[2]
        me = self.call("GET", "/wp/v2/users/me", {"context": "edit", "_fields": "id,name,roles,capabilities"})
        caps = me.get("capabilities", {})
        ns = root.get("namespaces", [])
        langs = []
        if "pll/v1" in ns:
            try:
                langs = [x["slug"] for x in self.call("GET", "/pll/v1/languages")]
            except ApError:
                pass
        return {
            "site": root.get("name"), "url": root.get("url"),
            "user": me.get("name"), "roles": me.get("roles"),
            "co_the_dang_bai": bool(caps.get("publish_posts")),
            "co_the_tai_anh": bool(caps.get("upload_files")),
            "polylang": "pll/v1" in ns, "ngon_ngu": langs, "rankmath": "rankmath/v1" in ns,
            "cau_noi_ap_bridge": "ap-bridge/v1" in ns,
            "goi_y": None if "ap-bridge/v1" in ns else
            "Chưa cài wp-bridge/ap-bridge.php → không gán được ngôn ngữ/bản dịch/SEO RankMath qua API",
        }

    def list(self, ptype: str, *, search: str | None = None, status: str = "any", per_page: int = 20,
             lang: str | None = None) -> list[dict[str, Any]]:
        rows = self.call("GET", f"/wp/v2/{rest_base(ptype)}", {
            "search": search, "status": status, "per_page": per_page, "context": "edit", "lang": lang,
            "_fields": "id,slug,status,date,link,title,ap_lang,ap_translations"})
        return [{"id": r["id"], "slug": r["slug"], "status": r["status"], "date": r["date"], "link": r["link"],
                 "title": (r.get("title") or {}).get("raw") or (r.get("title") or {}).get("rendered"),
                 "lang": r.get("ap_lang"), "translations": r.get("ap_translations")} for r in rows]

    def get(self, ptype: str, pid: int) -> dict[str, Any]:
        return self.call("GET", f"/wp/v2/{rest_base(ptype)}/{pid}", {"context": "edit"})

    def find_by_slug(self, ptype: str, slug: str, lang: str | None = None) -> dict[str, Any] | None:
        rows = self.call("GET", f"/wp/v2/{rest_base(ptype)}",
                         {"slug": slug, "status": "any", "context": "edit", "lang": lang, "_fields": "id,slug,link,status,ap_lang"})
        if lang:
            rows = [r for r in rows if r.get("ap_lang") in (None, lang)]
        return rows[0] if rows else None

    # ---------- ghi ----------
    def media(self, path: Path, *, alt: str = "", title: str | None = None, caption: str | None = None,
              lang: str | None = None) -> dict[str, Any]:
        path = Path(path)
        if not path.exists():
            raise ApError(f"Không thấy file ảnh {path}")
        ctype = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        res = self.call("POST", "/wp/v2/media", data=path.read_bytes(), headers={
            "Content-Type": ctype, "Content-Disposition": f'attachment; filename="{path.name}"'})
        upd: dict[str, Any] = {"alt_text": alt}
        if title:
            upd["title"] = title
        if caption:
            upd["caption"] = caption
        if lang:
            upd["ap_lang"] = lang
        try:
            self.call("POST", f"/wp/v2/media/{res['id']}", json_body=upd)
        except ApError:
            self.call("POST", f"/wp/v2/media/{res['id']}", json_body={k: v for k, v in upd.items() if k != "ap_lang"})
        return {"id": res["id"], "url": res.get("source_url")}

    def upsert(self, ptype: str, post: dict[str, Any]) -> dict[str, Any]:
        """post: title, slug, content (HTML), excerpt, status (draft|future|publish|pending), date,
        featured_media, lang, terms {taxonomy: [id,...]}, seo {title, description, focus_keyword}, id."""
        body: dict[str, Any] = {k: post[k] for k in ("title", "slug", "content", "excerpt", "status", "featured_media")
                                if post.get(k) not in (None, "")}
        if post.get("date"):
            from datetime import timezone as _tz
            body["date_gmt"] = parse_time(str(post["date"]), self.env).astimezone(_tz.utc).strftime("%Y-%m-%dT%H:%M:%S")
        for tax, ids in (post.get("terms") or {}).items():
            body[tax] = ids
        if post.get("lang"):
            body["ap_lang"] = post["lang"]
        seo = post.get("seo") or {}
        meta = {k2: seo[k1] for k1, k2 in (("title", "rank_math_title"), ("description", "rank_math_description"),
                                           ("focus_keyword", "rank_math_focus_keyword")) if seo.get(k1)}
        if meta:
            body["meta"] = meta
        pid = post.get("id")
        if not pid and post.get("slug"):
            found = self.find_by_slug(ptype, post["slug"], post.get("lang"))
            pid = found["id"] if found else None
        path = f"/wp/v2/{rest_base(ptype)}" + (f"/{pid}" if pid else "")
        res = self.call("POST", path, json_body=body)
        return {"id": res["id"], "status": res["status"], "link": res.get("link"), "date": res.get("date"),
                "lang": res.get("ap_lang"), "updated": bool(pid)}

    def link_translations(self, mapping: dict[str, int]) -> Any:
        return self.call("POST", "/ap-bridge/v1/translations", json_body={"ids": mapping})

    def terms(self, taxonomy: str, names: list[str]) -> list[int]:
        """Lấy id term theo tên/slug, tạo mới nếu chưa có."""
        ids = []
        for name in names:
            rows = self.call("GET", f"/wp/v2/{taxonomy}", {"search": name, "per_page": 20, "_fields": "id,name,slug"})
            hit = next((r for r in rows if r["name"].lower() == name.lower() or r["slug"] == name), None)
            if not hit:
                hit = self.call("POST", f"/wp/v2/{taxonomy}", json_body={"name": name})
            ids.append(hit["id"])
        return ids


def rest_base(ptype: str) -> str:
    return POST_TYPES.get(ptype, ptype)
