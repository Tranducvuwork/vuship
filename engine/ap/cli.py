"""ap — CLI của vuship: Web (WordPress) / Facebook Page / YouTube. Đọc hồ sơ vuship.json của dự án."""
from __future__ import annotations

import argparse
import getpass
import json
import sys
from pathlib import Path

from . import pack, qa
from .common import CONFIG_DIR, ENV_FILE, PROFILE, PROFILE_FILE, PROJECT_ROOT, ApError, load_env, out
from . import project


def _split(s: str | None) -> list[str]:
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def build() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="ap", description=__doc__)
    sub = p.add_subparsers(dest="group", required=True)

    sub.add_parser("doctor", help="Kiểm tra cấu hình + kết nối cả 3 kênh")
    sub.add_parser("profile", help="Xem hồ sơ dự án (vuship.json) và file cấu hình đang dùng")
    a = sub.add_parser("init", help="Tạo vuship.json ở thư mục hiện tại + file .env mẫu (chmod 600)")
    a.add_argument("--name", required=True, help="tên ngắn không dấu, VD mekatrip")
    a.add_argument("--brand")
    a.add_argument("--site-url", default="")
    a.add_argument("--langs", default="vi")
    a.add_argument("--channels", default="web,fb,yt")
    a.add_argument("--post-type", default="post")

    # ----- security -----
    sc = sub.add_parser("security", help="Bảo mật: quét bí mật, git hook, kiểm tra quyền file").add_subparsers(dest="cmd", required=True)
    a = sc.add_parser("scan", help="Quét token/mật khẩu lọt (mặc định: file trong dự án)")
    a.add_argument("path", nargs="?", default=".")
    a.add_argument("--staged", action="store_true", help="chỉ file đang chuẩn bị commit")
    a.add_argument("--history", action="store_true", help="toàn bộ lịch sử git")
    a.add_argument("--quiet", action="store_true", help="in ngắn ra stderr (dùng trong git hook)")
    a = sc.add_parser("hook", help="Cài git pre-commit chặn commit lộ bí mật")
    a.add_argument("--force", action="store_true")
    a = sc.add_parser("check", help="Kiểm tra quyền file .env, .gitignore, hook, bí mật trong dự án")
    a.add_argument("--fix", action="store_true", help="tự sửa quyền file, .gitignore, cài hook")

    # ----- pack -----
    pk = sub.add_parser("pack", help="Gói nội dung").add_subparsers(dest="cmd", required=True)
    a = pk.add_parser("init")
    a.add_argument("topic")
    a.add_argument("--root", default=str(PROJECT_ROOT))
    a.add_argument("--langs", default=",".join(PROFILE.get("langs") or ["vi"]))
    a.add_argument("--channels", default=",".join(PROFILE.get("channels") or ["web", "fb", "yt"]))
    a.add_argument("--post-type", default=PROFILE.get("post_type", "post"))
    a.add_argument("--when")
    for c in ("check", "status", "hash", "report"):
        pk.add_parser(c).add_argument("dir")
    a = pk.add_parser("approve")
    a.add_argument("dir")
    a.add_argument("gate", choices=["topic", "package"])
    a.add_argument("--by", default=getpass.getuser())
    a.add_argument("--note", default="")
    a = pk.add_parser("publish")
    a.add_argument("dir")
    a.add_argument("--only")
    a.add_argument("--dry-run", action="store_true")
    a = pk.add_parser("list")
    a.add_argument("--root", default=str(PROJECT_ROOT))

    # ----- wp -----
    w = sub.add_parser("wp", help="WordPress").add_subparsers(dest="cmd", required=True)
    w.add_parser("status")
    a = w.add_parser("list")
    a.add_argument("--type", default=PROFILE.get("post_type", "post"))
    a.add_argument("--search")
    a.add_argument("--status", default="any")
    a.add_argument("--lang")
    a.add_argument("--per-page", type=int, default=20)
    a = w.add_parser("get")
    a.add_argument("id", type=int)
    a.add_argument("--type", default=PROFILE.get("post_type", "post"))
    a = w.add_parser("media")
    a.add_argument("file")
    a.add_argument("--alt", required=True)
    a.add_argument("--title")
    a.add_argument("--lang")
    a = w.add_parser("upsert", help="Tạo/cập nhật 1 bài từ file JSON (mặc định status=draft)")
    a.add_argument("json_file")
    a.add_argument("--type", default=PROFILE.get("post_type", "post"))
    a = w.add_parser("link")
    a.add_argument("mapping", help="vi=12,en=13,zh=14")

    # ----- fb -----
    f = sub.add_parser("fb", help="Facebook Page").add_subparsers(dest="cmd", required=True)
    f.add_parser("status")
    f.add_parser("scheduled")
    a = f.add_parser("posts")
    a.add_argument("--limit", type=int, default=10)
    a = f.add_parser("post", help="Đăng/hẹn giờ 1 bài (yêu cầu người dùng duyệt trước)")
    a.add_argument("--message-file", required=True)
    a.add_argument("--link")
    a.add_argument("--image")
    a.add_argument("--video")
    a.add_argument("--when")
    a = f.add_parser("comments")
    a.add_argument("post_id")
    a = f.add_parser("reply")
    a.add_argument("comment_id")
    a.add_argument("--message", required=True)
    a = f.add_parser("insights")
    a.add_argument("--metric", default="page_post_engagements,page_follows")
    a.add_argument("--period", default="day")
    a.add_argument("--object")

    # ----- yt -----
    y = sub.add_parser("yt", help="YouTube").add_subparsers(dest="cmd", required=True)
    y.add_parser("auth")
    y.add_parser("status")
    a = y.add_parser("videos")
    a.add_argument("--limit", type=int, default=20)
    a = y.add_parser("upload")
    a.add_argument("file")
    a.add_argument("--title", required=True)
    a.add_argument("--description-file")
    a.add_argument("--tags")
    a.add_argument("--thumbnail")
    a.add_argument("--publish-at")
    a.add_argument("--privacy", default="private")
    a.add_argument("--lang")
    a.add_argument("--playlist")
    a = y.add_parser("update")
    a.add_argument("video_id")
    a.add_argument("--title")
    a.add_argument("--description-file")
    a.add_argument("--tags")
    a.add_argument("--publish-at")
    a.add_argument("--privacy")
    a = y.add_parser("thumbnail")
    a.add_argument("video_id")
    a.add_argument("image")
    a = y.add_parser("comments")
    a.add_argument("video_id")
    a = y.add_parser("reply")
    a.add_argument("thread_id")
    a.add_argument("--text", required=True)
    return p


def run(argv: list[str]) -> int:
    args = build().parse_args(argv)
    env = load_env()
    g, c = args.group, getattr(args, "cmd", None)

    if g == "profile":
        rep = {"profile_file": str(PROFILE_FILE) if PROFILE_FILE else None, "profile": PROFILE,
               "env_file": str(ENV_FILE), "env_ton_tai": ENV_FILE.exists(), "config_dir": str(CONFIG_DIR)}
        if not PROFILE_FILE:
            rep["goi_y"] = "Chưa có vuship.json — chạy `ap init --name <ten-du-an> --site-url <url>` trong thư mục dự án"
        out(rep)
        return 0

    if g == "init":
        out(project.init(Path.cwd(), name=args.name, brand=args.brand, site_url=args.site_url,
                         langs=_split(args.langs), channels=_split(args.channels), post_type=args.post_type))
        return 0

    if g == "security":
        from . import security as sec
        if c == "scan":
            mode = "staged" if args.staged else "history" if args.history else "files"
            hits = sec.scan(Path(args.path), mode)
            if args.quiet:
                for h in hits:
                    print(f"  {h['file']}:{h['line']}  {h['loai']}  {h['trich']}", file=sys.stderr)
            else:
                out({"che_do": mode, "phat_hien": hits,
                     "ket_qua": "SẠCH" if not hits else "CÓ BÍ MẬT — gỡ ra, đổi (thu hồi) token đã lộ"})
            return 1 if hits else 0
        try:
            if c == "hook":
                out(sec.install_hook(Path.cwd(), force=args.force))
            elif c == "check":
                r = sec.check(Path.cwd(), fix=args.fix)
                out(r)
                return 0 if r["ket_qua"] == "ĐẠT" else 2
        except RuntimeError as e:
            raise ApError(str(e)) from None
        return 0

    if g == "doctor":
        rep = {"profile_file": str(PROFILE_FILE) if PROFILE_FILE else None,
               "env_file": str(ENV_FILE), "env_ton_tai": ENV_FILE.exists(), "tu_cam": len(qa.banned_words())}
        from .security import permission_warnings
        rep["bao_mat"] = permission_warnings() or "OK"
        for name, mod, cls in (("wp", "wp", "WP"), ("fb", "fb", "FB"), ("yt", "yt", "YT")):
            try:
                m = __import__(f"ap.{mod}", fromlist=[cls])
                rep[name] = getattr(m, cls)(env).status()
            except ApError as e:
                rep[name] = {"loi": str(e)}
        out(rep)
        return 0

    if g == "pack":
        if c == "init":
            d = pack.init(args.topic, root=Path(args.root), langs=_split(args.langs), channels=_split(args.channels),
                          post_type=args.post_type, when=args.when, env=env)
            print(d)
        elif c == "check":
            r = qa.check(Path(args.dir), pack.load(Path(args.dir)), env)
            out(r)
            return 0 if r["ket_qua"] == "ĐẠT" else 2
        elif c == "approve":
            out(pack.approve(Path(args.dir), args.gate, by=args.by, note=args.note, env=env))
        elif c == "publish":
            out(pack.publish(Path(args.dir), env=env, only=_split(args.only) or None, dry_run=args.dry_run))
        elif c == "status":
            out(pack.status(Path(args.dir), env))
        elif c == "hash":
            print(pack.content_hash(Path(args.dir), pack.load(Path(args.dir))))
        elif c == "list":
            out(pack.list_all(Path(args.root)))
        elif c == "report":
            out(pack.report(Path(args.dir), env))
        return 0

    if g == "wp":
        from .wp import WP
        wp = WP(env)
        if c == "status":
            out(wp.status())
        elif c == "list":
            out(wp.list(args.type, search=args.search, status=args.status, per_page=args.per_page, lang=args.lang))
        elif c == "get":
            r = wp.get(args.type, args.id)
            out({k: r.get(k) for k in ("id", "slug", "status", "date", "link", "title", "excerpt", "ap_lang", "ap_translations", "meta")})
        elif c == "media":
            out(wp.media(Path(args.file), alt=args.alt, title=args.title, lang=args.lang))
        elif c == "upsert":
            post = json.loads(Path(args.json_file).read_text(encoding="utf-8"))
            if post.get("content_file"):
                post["content"] = (Path(args.json_file).parent / post.pop("content_file")).read_text(encoding="utf-8")
            post.setdefault("status", "draft")
            out(wp.upsert(args.type, post))
        elif c == "link":
            out(wp.link_translations({k: int(v) for k, v in (x.split("=") for x in _split(args.mapping))}))
        return 0

    if g == "fb":
        from .fb import FB
        fb = FB(env)
        if c == "status":
            out(fb.status())
        elif c == "scheduled":
            out(fb.scheduled())
        elif c == "posts":
            out(fb.posts(args.limit))
        elif c == "post":
            out(fb.publish(message=Path(args.message_file).read_text(encoding="utf-8").strip(), link=args.link,
                           image=args.image, video=args.video, when=args.when))
        elif c == "comments":
            out(fb.comments(args.post_id))
        elif c == "reply":
            out(fb.reply(args.comment_id, args.message))
        elif c == "insights":
            out(fb.insights(args.metric, args.period, args.object))
        return 0

    if g == "yt":
        from .yt import YT
        yt = YT(env)
        desc = lambda p: Path(p).read_text(encoding="utf-8") if p else None  # noqa: E731
        if c == "auth":
            out(yt.auth())
        elif c == "status":
            out(yt.status())
        elif c == "videos":
            out(yt.videos(args.limit))
        elif c == "upload":
            out(yt.upload(file=args.file, title=args.title, description=desc(args.description_file) or "",
                          tags=_split(args.tags), thumbnail=args.thumbnail, publish_at=args.publish_at,
                          privacy=args.privacy, lang=args.lang, playlist=args.playlist))
        elif c == "update":
            out(yt.update(args.video_id, title=args.title, description=desc(args.description_file),
                          tags=_split(args.tags) if args.tags else None, publish_at=args.publish_at, privacy=args.privacy))
        elif c == "thumbnail":
            out({"thumbnail": yt.thumbnail(args.video_id, args.image)})
        elif c == "comments":
            out(yt.comments(args.video_id))
        elif c == "reply":
            out(yt.reply(args.thread_id, args.text))
        return 0
    return 1


def main() -> None:
    try:
        sys.exit(run(sys.argv[1:]))
    except ApError as e:
        print(f"LỖI: {e}", file=sys.stderr)
        sys.exit(1)
