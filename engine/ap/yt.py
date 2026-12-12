"""YouTube Data API v3 bằng OAuth (thư viện chuẩn). Dùng chung định dạng token.json với
token google-auth (authorized user) của các công cụ khác nên có thể trỏ YT_SECRETS_DIR sang đó."""
from __future__ import annotations

import http.server
import json
import secrets
import threading
import urllib.parse
import webbrowser
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from .common import CONFIG_DIR, PROFILE, ApError, http, now, parse_time

SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube",
          "https://www.googleapis.com/auth/youtube.force-ssl", "https://www.googleapis.com/auth/yt-analytics.readonly"]
API = "https://www.googleapis.com/youtube/v3"
UPLOAD = "https://www.googleapis.com/upload/youtube/v3"
CHUNK = 8 * 1024 * 1024


class YT:
    def __init__(self, env: dict[str, str]):
        self.env = env
        self.dir = Path(env.get("YT_SECRETS_DIR") or CONFIG_DIR / "youtube").expanduser()
        self.client_file = self.dir / "client_secret.json"
        self.token_file = self.dir / "token.json"

    # ---------- OAuth ----------
    def _client(self) -> dict[str, str]:
        if not self.client_file.exists():
            raise ApError(f"Thiếu {self.client_file} (tải OAuth client 'Desktop app' từ Google Cloud Console)")
        d = json.loads(self.client_file.read_text())
        return d.get("installed") or d.get("web") or d

    def auth(self) -> dict[str, Any]:
        c = self._client()
        state = secrets.token_urlsafe(16)
        got: dict[str, str] = {}

        class H(http.server.BaseHTTPRequestHandler):
            def do_GET(self):  # noqa: N802
                q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(self.path).query))
                got.update(q)
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.end_headers()
                self.wfile.write("Đã xác thực xong, quay lại terminal.".encode())

            def log_message(self, *a):
                pass

        srv = http.server.HTTPServer(("127.0.0.1", 0), H)
        redirect = f"http://127.0.0.1:{srv.server_port}/"
        url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({
            "client_id": c["client_id"], "redirect_uri": redirect, "response_type": "code",
            "scope": " ".join(SCOPES), "access_type": "offline", "prompt": "consent", "state": state})
        print(f"Mở trình duyệt để đăng nhập kênh YouTube:\n{url}")
        webbrowser.open(url)
        t = threading.Thread(target=srv.handle_request)
        t.start()
        t.join(timeout=300)
        srv.server_close()
        if got.get("state") != state or "code" not in got:
            raise ApError("Không nhận được mã xác thực (hết 5 phút hoặc bị từ chối)")
        tok = http("POST", "https://oauth2.googleapis.com/token", form={
            "code": got["code"], "client_id": c["client_id"], "client_secret": c["client_secret"],
            "redirect_uri": redirect, "grant_type": "authorization_code"})[2]
        self._save(tok, c)
        return {"ok": True, "token_file": str(self.token_file)}

    def _save(self, tok: dict[str, Any], c: dict[str, str]) -> None:
        old = json.loads(self.token_file.read_text()) if self.token_file.exists() else {}
        exp = datetime.now(timezone.utc) + timedelta(seconds=int(tok.get("expires_in", 3600)) - 60)
        data = {**old, "token": tok["access_token"], "refresh_token": tok.get("refresh_token") or old.get("refresh_token"),
                "token_uri": "https://oauth2.googleapis.com/token", "client_id": c["client_id"],
                "client_secret": c["client_secret"], "scopes": old.get("scopes") or SCOPES,
                "expiry": exp.strftime("%Y-%m-%dT%H:%M:%S.%fZ")}
        self.dir.mkdir(parents=True, exist_ok=True)
        self.token_file.write_text(json.dumps(data, indent=2))
        self.token_file.chmod(0o600)

    def _token(self) -> str:
        if not self.token_file.exists():
            raise ApError(f"Chưa xác thực YouTube: chạy `ap yt auth` (token lưu ở {self.token_file})")
        t = json.loads(self.token_file.read_text())
        exp = t.get("expiry")
        fresh = False
        if exp:
            try:
                fresh = datetime.fromisoformat(exp.replace("Z", "+00:00")).replace(tzinfo=timezone.utc) > datetime.now(timezone.utc)
            except ValueError:
                fresh = False
        if fresh and t.get("token"):
            return t["token"]
        tok = http("POST", t.get("token_uri", "https://oauth2.googleapis.com/token"), form={
            "client_id": t["client_id"], "client_secret": t["client_secret"],
            "refresh_token": t["refresh_token"], "grant_type": "refresh_token"})[2]
        self._save(tok, {"client_id": t["client_id"], "client_secret": t["client_secret"]})
        return tok["access_token"]

    def call(self, method: str, url: str, params: dict[str, Any] | None = None, **kw: Any) -> Any:
        if params:
            url += "?" + urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        h = {"Authorization": f"Bearer {self._token()}"}
        h.update(kw.pop("headers", {}))
        return http(method, url, headers=h, env=self.env, **kw)

    # ---------- đọc ----------
    def status(self) -> dict[str, Any]:
        r = self.call("GET", f"{API}/channels", {"part": "snippet,statistics", "mine": "true"})[2]
        items = r.get("items") or []
        if not items:
            raise ApError("Tài khoản đã đăng nhập không có kênh YouTube")
        ch = items[0]
        return {"channel": ch["snippet"]["title"], "id": ch["id"], "subscribers": ch["statistics"].get("subscriberCount"),
                "videos": ch["statistics"].get("videoCount"), "secrets_dir": str(self.dir)}

    def videos(self, limit: int = 20) -> list[dict[str, Any]]:
        ch = self.call("GET", f"{API}/channels", {"part": "contentDetails", "mine": "true"})[2]["items"][0]
        up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
        pl = self.call("GET", f"{API}/playlistItems", {"part": "contentDetails", "playlistId": up, "maxResults": min(limit, 50)})[2]
        ids = ",".join(i["contentDetails"]["videoId"] for i in pl.get("items", []))
        if not ids:
            return []
        v = self.call("GET", f"{API}/videos", {"part": "snippet,status,statistics", "id": ids})[2]
        return [{"id": x["id"], "title": x["snippet"]["title"], "privacy": x["status"]["privacyStatus"],
                 "publishAt": x["status"].get("publishAt"), "views": x["statistics"].get("viewCount"),
                 "likes": x["statistics"].get("likeCount"), "comments": x["statistics"].get("commentCount")}
                for x in v.get("items", [])]

    def comments(self, video_id: str, limit: int = 50) -> list[dict[str, Any]]:
        r = self.call("GET", f"{API}/commentThreads", {"part": "snippet", "videoId": video_id,
                                                       "maxResults": min(limit, 100), "order": "time"})[2]
        return [{"id": i["id"], "text": i["snippet"]["topLevelComment"]["snippet"]["textOriginal"],
                 "time": i["snippet"]["topLevelComment"]["snippet"]["publishedAt"],
                 "replies": i["snippet"].get("totalReplyCount", 0)} for i in r.get("items", [])]

    def reply(self, thread_id: str, text: str) -> Any:
        return self.call("POST", f"{API}/comments", {"part": "snippet"},
                         json_body={"snippet": {"parentId": thread_id, "textOriginal": text}})[2]

    # ---------- ghi ----------
    def upload(self, *, file: str, title: str, description: str = "", tags: list[str] | None = None,
               category: str | None = None, privacy: str = "private", publish_at: str | None = None,
               lang: str | None = None, made_for_kids: bool = False, thumbnail: str | None = None,
               playlist: str | None = None) -> dict[str, Any]:
        path = Path(file)
        if not path.exists():
            raise ApError(f"Không thấy video {path}")
        status: dict[str, Any] = {"privacyStatus": privacy, "selfDeclaredMadeForKids": made_for_kids}
        if publish_at:
            dt = parse_time(publish_at, self.env)
            if dt <= now(self.env) + timedelta(minutes=15):
                raise ApError("publishAt phải ở tương lai (cách hiện tại > 15 phút)")
            status.update(privacyStatus="private", publishAt=dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z"))
        snippet: dict[str, Any] = {"title": title[:100], "description": description[:5000], "tags": tags or [],
                                   "categoryId": category or PROFILE.get("yt_category", "22")}
        if lang:
            snippet["defaultLanguage"] = snippet["defaultAudioLanguage"] = lang
        size = path.stat().st_size
        _, hdr, _ = self.call("POST", f"{UPLOAD}/videos", {"uploadType": "resumable", "part": "snippet,status"},
                              json_body={"snippet": snippet, "status": status},
                              headers={"X-Upload-Content-Length": str(size), "X-Upload-Content-Type": "video/*"})
        loc = hdr.get("Location") or hdr.get("location")
        if not loc:
            raise ApError("YouTube không trả URL upload")
        res: Any = None
        with path.open("rb") as f:
            start = 0
            while start < size:
                chunk = f.read(CHUNK)
                end = start + len(chunk) - 1
                try:
                    st, _, res = http("PUT", loc, data=chunk, timeout=900, env=self.env, headers={
                        "Authorization": f"Bearer {self._token()}", "Content-Length": str(len(chunk)),
                        "Content-Range": f"bytes {start}-{end}/{size}"})
                except ApError as e:
                    if "HTTP 308" not in str(e):
                        raise
                start = end + 1
        vid = res["id"]
        out = {"id": vid, "url": f"https://youtu.be/{vid}", "privacy": res["status"]["privacyStatus"],
               "publishAt": res["status"].get("publishAt")}
        if thumbnail:
            out["thumbnail"] = self.thumbnail(vid, thumbnail)
        if playlist:
            out["playlist"] = self.add_to_playlist(playlist, vid)
        return out

    def thumbnail(self, video_id: str, image: str) -> str:
        p = Path(image)
        if p.stat().st_size > 2 * 1024 * 1024:
            raise ApError("Thumbnail phải ≤ 2MB")
        ctype = "image/png" if p.suffix.lower() == ".png" else "image/jpeg"
        self.call("POST", f"{UPLOAD}/thumbnails/set", {"videoId": video_id}, data=p.read_bytes(),
                  headers={"Content-Type": ctype})
        return "ok"

    def add_to_playlist(self, playlist_id: str, video_id: str) -> str:
        self.call("POST", f"{API}/playlistItems", {"part": "snippet"}, json_body={
            "snippet": {"playlistId": playlist_id, "resourceId": {"kind": "youtube#video", "videoId": video_id}}})
        return "ok"

    def update(self, video_id: str, *, title: str | None = None, description: str | None = None,
               tags: list[str] | None = None, publish_at: str | None = None, privacy: str | None = None) -> Any:
        cur = self.call("GET", f"{API}/videos", {"part": "snippet,status", "id": video_id})[2]["items"][0]
        sn, st = cur["snippet"], cur["status"]
        if title:
            sn["title"] = title[:100]
        if description is not None:
            sn["description"] = description[:5000]
        if tags is not None:
            sn["tags"] = tags
        if privacy:
            st["privacyStatus"] = privacy
        if publish_at:
            st["privacyStatus"] = "private"
            st["publishAt"] = parse_time(publish_at, self.env).astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000Z")
        body = {"id": video_id, "snippet": {k: sn[k] for k in ("title", "description", "tags", "categoryId") if k in sn},
                "status": {k: st[k] for k in ("privacyStatus", "publishAt", "selfDeclaredMadeForKids") if k in st}}
        return self.call("PUT", f"{API}/videos", {"part": "snippet,status"}, json_body=body)[2]["status"]
