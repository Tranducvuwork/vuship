"""Facebook Page qua Graph API (Page access token). Hẹn giờ native: published=false + scheduled_publish_time
(cửa sổ Facebook cho phép: 10 phút – 30 ngày)."""
from __future__ import annotations

from datetime import timedelta
from pathlib import Path
from typing import Any

from .common import ApError, http, multipart, need, now, parse_time

MIN_AHEAD = timedelta(minutes=10)
MAX_AHEAD = timedelta(days=30)


class FB:
    def __init__(self, env: dict[str, str]):
        self.env = env
        self.page_id, self.token = need(env, "FB_PAGE_ID", "FB_PAGE_ACCESS_TOKEN")
        self.ver = env.get("FB_GRAPH_VERSION", "v24.0")

    def url(self, path: str, video: bool = False) -> str:
        host = "graph-video.facebook.com" if video else "graph.facebook.com"
        return f"https://{host}/{self.ver}/{path.lstrip('/')}"

    def get(self, path: str, **params: Any) -> Any:
        import urllib.parse
        params["access_token"] = self.token
        return http("GET", self.url(path) + "?" + urllib.parse.urlencode(params), env=self.env)[2]

    def post(self, path: str, form: dict[str, Any], video: bool = False) -> Any:
        form = dict(form, access_token=self.token)
        return http("POST", self.url(path, video), form=form, env=self.env)[2]

    def status(self) -> dict[str, Any]:
        me = self.get(self.page_id, fields="id,name,link,fan_count,followers_count")
        return {"page": me.get("name"), "id": me.get("id"), "link": me.get("link"),
                "followers": me.get("followers_count", me.get("fan_count")), "graph_version": self.ver}

    def _when(self, when: str | None) -> dict[str, Any]:
        if not when:
            return {"published": "true"}
        dt = parse_time(when, self.env)
        delta = dt - now(self.env)
        if delta < MIN_AHEAD or delta > MAX_AHEAD:
            raise ApError(f"Giờ hẹn {dt.isoformat()} phải cách hiện tại 10 phút – 30 ngày (Facebook quy định)")
        return {"published": "false", "scheduled_publish_time": str(int(dt.timestamp()))}

    def publish(self, *, message: str, link: str | None = None, image: str | None = None,
                video: str | None = None, title: str | None = None, when: str | None = None) -> dict[str, Any]:
        """Đăng hoặc hẹn giờ 1 bài. image/video: đường dẫn file local hoặc URL công khai."""
        sched = self._when(when)
        if video:
            fields = {"description": message, "title": title, **sched}
            if str(video).startswith("http"):
                res = self.post(f"{self.page_id}/videos", dict(fields, file_url=video), video=True)
            else:
                body, ctype = multipart(dict(fields, access_token=self.token), {"source": Path(video)})
                res = http("POST", self.url(f"{self.page_id}/videos", True), data=body,
                           headers={"Content-Type": ctype}, timeout=1800, env=self.env)[2]
            kind = "video"
        elif image:
            fields = {"caption": message + (f"\n\n{link}" if link else ""), **sched}
            if str(image).startswith("http"):
                res = self.post(f"{self.page_id}/photos", dict(fields, url=image))
            else:
                body, ctype = multipart(dict(fields, access_token=self.token), {"source": Path(image)})
                res = http("POST", self.url(f"{self.page_id}/photos"), data=body,
                           headers={"Content-Type": ctype}, timeout=300, env=self.env)[2]
            kind = "photo"
        else:
            res = self.post(f"{self.page_id}/feed", {"message": message, "link": link, **sched})
            kind = "feed"
        return {"kind": kind, "id": res.get("post_id") or res.get("id"), "scheduled": sched.get("published") == "false",
                "scheduled_publish_time": sched.get("scheduled_publish_time")}

    def scheduled(self) -> list[dict[str, Any]]:
        r = self.get(f"{self.page_id}/scheduled_posts", fields="id,message,scheduled_publish_time,permalink_url")
        return r.get("data", [])

    def posts(self, limit: int = 10) -> list[dict[str, Any]]:
        r = self.get(f"{self.page_id}/posts", limit=limit,
                     fields="id,message,created_time,permalink_url,shares,comments.summary(true).limit(0),reactions.summary(true).limit(0)")
        rows = []
        for p in r.get("data", []):
            rows.append({"id": p["id"], "time": p.get("created_time"), "link": p.get("permalink_url"),
                         "message": (p.get("message") or "")[:120],
                         "reactions": p.get("reactions", {}).get("summary", {}).get("total_count"),
                         "comments": p.get("comments", {}).get("summary", {}).get("total_count"),
                         "shares": (p.get("shares") or {}).get("count", 0)})
        return rows

    def comments(self, post_id: str, limit: int = 50) -> list[dict[str, Any]]:
        r = self.get(f"{post_id}/comments", limit=limit, filter="toplevel", order="reverse_chronological",
                     fields="id,message,created_time,comment_count,can_reply_privately")
        # Không lưu tên/ID người bình luận vào file: chỉ giữ nội dung để soạn trả lời.
        return [{"id": c["id"], "time": c.get("created_time"), "message": c.get("message"),
                 "replies": c.get("comment_count", 0)} for c in r.get("data", [])]

    def reply(self, comment_id: str, message: str) -> dict[str, Any]:
        return self.post(f"{comment_id}/comments", {"message": message})

    def insights(self, metrics: str, period: str = "day", obj: str | None = None) -> Any:
        try:
            return self.get(f"{obj or self.page_id}/insights", metric=metrics, period=period).get("data", [])
        except ApError as e:
            raise ApError(f"{e} — Meta hay đổi/khai tử metric; thử metric khác (VD page_views_total, "
                          "page_post_engagements, page_follows)") from None
