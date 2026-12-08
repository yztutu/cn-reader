#!/usr/bin/env python3
"""Read public Bilibili (哔哩哔哩) content — no login, no API key.

Commands:
    python3 read_bilibili.py video <BV-id-or-URL>   # title, stats, description
    python3 read_bilibili.py comments <BV-id>       # top comments of a video
    python3 read_bilibili.py popular                # currently popular videos
    python3 read_bilibili.py search <keyword>       # search videos

Uses Bilibili's public web API. Some endpoints require the platform's
public "wbi" request signature; it is computed locally from values the
platform itself publishes (the nav endpoint), no credentials involved.
Only publicly visible content is read.

Exit code 0 on success, 1 on failure (message on stderr).
"""

import argparse
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from http.cookiejar import CookieJar

BASE = "https://api.bilibili.com"
UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)

ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"

# Character permutation published by the platform for mixing signing keys.
MIXIN_PERM = [
    46, 47, 18, 2, 53, 8, 23, 32, 15, 50, 10, 31, 58, 3, 45, 35, 27, 43, 5,
    49, 33, 9, 42, 19, 29, 28, 14, 39, 12, 38, 41, 13, 37, 48, 7, 16, 24, 55,
    40, 61, 26, 17, 0, 1, 60, 51, 30, 4, 22, 25, 54, 21, 56, 59, 6, 63, 57,
    62, 11, 36, 20, 34, 44, 52,
]

_opener = urllib.request.build_opener(
    urllib.request.HTTPCookieProcessor(CookieJar())
)
_warmed = False
_mixin_key = None


def _request(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": UA, "Referer": "https://www.bilibili.com/"}
    )
    with _opener.open(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def warm_up():
    """Visit the homepage once so the platform issues a visitor cookie."""
    global _warmed
    if _warmed:
        return
    _warmed = True
    try:
        req = urllib.request.Request(
            "https://www.bilibili.com/", headers={"User-Agent": UA}
        )
        _opener.open(req, timeout=15).read(1024)
    except Exception:
        pass  # best effort only


def get_mixin_key():
    global _mixin_key
    if _mixin_key:
        return _mixin_key
    data = _request(f"{BASE}/x/web-interface/nav")
    wbi = (data.get("data") or {}).get("wbi_img") or {}
    img_key = wbi.get("img_url", "").rsplit("/", 1)[-1].split(".")[0]
    sub_key = wbi.get("sub_url", "").rsplit("/", 1)[-1].split(".")[0]
    raw = img_key + sub_key
    _mixin_key = "".join(raw[i] for i in MIXIN_PERM if i < len(raw))[:32]
    return _mixin_key


def signed_url(path, params):
    """Build a wbi-signed API URL for endpoints that require one."""
    params = dict(params)
    params["wts"] = int(time.time())
    filtered = {}
    for key in sorted(params):
        value = str(params[key])
        for ch in "!'()*":
            value = value.replace(ch, "")
        filtered[key] = value
    query = urllib.parse.urlencode(filtered)
    w_rid = hashlib.md5((query + get_mixin_key()).encode()).hexdigest()
    return f"{BASE}{path}?{query}&w_rid={w_rid}"


def api_get(path, params=None, signed=False):
    warm_up()
    if signed:
        url = signed_url(path, params or {})
    else:
        qs = urllib.parse.urlencode(params or {})
        url = f"{BASE}{path}" + (f"?{qs}" if qs else "")
    data = _request(url)
    if data.get("code") != 0:
        raise RuntimeError(
            f"API error {data.get('code')}: {data.get('message', 'unknown')}"
        )
    return data.get("data") or {}


def extract_bvid(ref):
    m = re.search(r"(BV[0-9A-Za-z]{10})", ref)
    return m.group(1) if m else None


def fmt_count(n):
    n = int(n or 0)
    if n >= 100_000_000:
        return f"{n / 100_000_000:.1f}亿"
    if n >= 10_000:
        return f"{n / 10_000:.1f}万"
    return str(n)


def fmt_duration(seconds):
    seconds = int(seconds or 0)
    return f"{seconds // 60}:{seconds % 60:02d}"


def strip_tags(text):
    return re.sub(r"<[^>]+>", "", text or "")


def video_detail(bvid):
    return api_get("/x/web-interface/view", {"bvid": bvid})


def cmd_video(ref):
    bvid = extract_bvid(ref)
    if not bvid:
        print("error: no BV id found in that reference", file=sys.stderr)
        return 1
    d = video_detail(bvid)
    stat = d.get("stat") or {}
    owner = (d.get("owner") or {}).get("name", "")
    pub = time.strftime("%Y-%m-%d", time.localtime(d.get("pubdate", 0)))
    print(f"【{d.get('title', '')}】")
    print(f"UP主: {owner} · 发布: {pub} · 时长: {fmt_duration(d.get('duration'))}")
    print(
        f"▶ {fmt_count(stat.get('view'))}  💬 {fmt_count(stat.get('danmaku'))}弹幕  "
        f"♥ {fmt_count(stat.get('like'))}  🪙 {fmt_count(stat.get('coin'))}  "
        f"⭐ {fmt_count(stat.get('favorite'))}  🔁 {fmt_count(stat.get('share'))}"
    )
    desc = (d.get("desc") or "").strip()
    if desc:
        print()
        print(desc[:800])
    print()
    print(f"https://www.bilibili.com/video/{bvid}")
    return 0


def cmd_comments(ref, limit):
    bvid = extract_bvid(ref)
    if not bvid:
        print("error: no BV id found in that reference", file=sys.stderr)
        return 1
    detail = video_detail(bvid)
    aid = detail.get("aid")
    data = api_get(
        "/x/v2/reply", {"type": 1, "oid": aid, "sort": 2, "pn": 1, "ps": limit}
    )
    replies = data.get("replies") or []
    print(f"《{detail.get('title', '')}》热门评论")
    print("=" * 40)
    if not replies:
        print("(no comments returned)")
        return 0
    for r in replies[:limit]:
        member = r.get("member") or {}
        content = (r.get("content") or {}).get("message", "")
        print(f"{member.get('uname', '')}  ♥ {fmt_count(r.get('like'))}")
        print(f"  {content}")
        print()
    return 0


def cmd_popular(limit):
    data = api_get("/x/web-interface/popular", {"pn": 1, "ps": limit}, signed=True)
    items = data.get("list") or []
    print("B站热门 Bilibili Popular")
    print("=" * 40)
    for i, v in enumerate(items[:limit], 1):
        stat = v.get("stat") or {}
        owner = (v.get("owner") or {}).get("name", "")
        print(f"{i:>2}. {v.get('title', '')}")
        print(f"    {owner} · ▶ {fmt_count(stat.get('view'))} · {v.get('bvid', '')}")
    return 0


def cmd_search(keyword, limit):
    data = api_get(
        "/x/web-interface/search/type",
        {"search_type": "video", "keyword": keyword, "page": 1},
        signed=True,
    )
    results = data.get("result") or []
    print(f"搜索「{keyword}」")
    print("=" * 40)
    if not results:
        print("(no results)")
        return 0
    for i, v in enumerate(results[:limit], 1):
        print(f"{i:>2}. {strip_tags(v.get('title', ''))}")
        print(
            f"    {v.get('author', '')} · ▶ {fmt_count(v.get('play'))} · "
            f"{v.get('bvid', '')}"
        )
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read public Bilibili content without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("video", help="video details")
    p.add_argument("ref", help="BV id or video URL")
    p = sub.add_parser("comments", help="top comments of a video")
    p.add_argument("ref", help="BV id or video URL")
    p.add_argument("--limit", type=int, default=10)
    p = sub.add_parser("popular", help="popular videos right now")
    p.add_argument("--limit", type=int, default=10)
    p = sub.add_parser("search", help="search videos by keyword")
    p.add_argument("keyword")
    p.add_argument("--limit", type=int, default=10)
    args = ap.parse_args(argv)

    try:
        if args.cmd == "video":
            rc = cmd_video(args.ref)
        elif args.cmd == "comments":
            rc = cmd_comments(args.ref, args.limit)
        elif args.cmd == "popular":
            rc = cmd_popular(args.limit)
        else:
            rc = cmd_search(args.keyword, args.limit)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except (urllib.error.URLError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
