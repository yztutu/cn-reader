#!/usr/bin/env python3
"""Read public Baidu Tieba (百度贴吧) threads — no login.

Commands:
    python3 read_tieba.py thread <tid-or-URL>   # read a thread's posts (page 1)
    python3 read_tieba.py forum <forum-name>    # list a forum's current threads

The normal Tieba web pages refuse most non-browser / datacenter
visitors, so this script talks to the platform's public client API
(c.tieba.baidu.com) instead — the same API the mobile app uses for
public browsing. Requests carry the app API's public request signature,
computed locally; no account and no credentials are involved. Only
publicly visible threads are read.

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

API = "https://c.tieba.baidu.com"
APP_UA = "bdtb for Android 12.35.1.0"
# Public signing suffix used by the Tieba client API (documented in many
# open-source clients); it is an app-level constant, not a user secret.
SIGN_SUFFIX = "tiebaclient!!!"

ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"

BASE_PARAMS = {
    "_client_type": "2",
    "_client_version": "12.35.1.0",
    "_phone_imei": "000000000000000",
    "net_type": "1",
    "model": "Pixel 8",
}


def api_call(path, extra):
    params = dict(BASE_PARAMS)
    params.update(extra)
    params["timestamp"] = str(int(time.time() * 1000))
    raw = "".join(f"{k}={params[k]}" for k in sorted(params)) + SIGN_SUFFIX
    params["sign"] = hashlib.md5(raw.encode("utf-8")).hexdigest().upper()
    req = urllib.request.Request(
        API + path,
        data=urllib.parse.urlencode(params).encode("utf-8"),
        headers={
            "User-Agent": APP_UA,
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if str(data.get("error_code", "0")) != "0":
        raise RuntimeError(
            f"Tieba API error {data.get('error_code')}: "
            f"{data.get('error_msg', 'unknown')}"
        )
    return data


def segment_text(seg):
    kind = seg.get("type")
    if kind == 0:
        return seg.get("text", "")
    if kind == 1:
        return seg.get("text", "") or seg.get("link", "")
    if kind == 2:
        return seg.get("text", "") or seg.get("c", "")
    if kind == 3:
        return " [图片] "
    if kind == 4:
        return "@" + seg.get("text", "")
    if kind in (18, 27):
        return " [视频] "
    return seg.get("text", "")


def extract_tid(ref):
    m = re.search(r"tieba\.baidu\.com/p/(\d+)", ref)
    if m:
        return m.group(1)
    if re.fullmatch(r"\d+", ref.strip()):
        return ref.strip()
    return None


def cmd_thread(ref, limit):
    tid = extract_tid(ref)
    if not tid:
        print("error: no thread id found in that reference", file=sys.stderr)
        return 1
    data = api_call(
        "/c/f/pb/page",
        {
            "kz": tid,
            "pn": "1",
            "rn": "30",
            "with_floor": "1",
            "q_type": "2",
            "is_ajax": "1",
            "from": "1008621x",
        },
    )
    thread = data.get("thread") or {}
    forum = (data.get("forum") or {}).get("name", "")
    users = {}
    for u in data.get("user_list") or []:
        users[u.get("id")] = u.get("name_show") or u.get("name") or ""
    posts = data.get("post_list") or []
    if not posts:
        print("error: no posts returned (thread may be deleted)", file=sys.stderr)
        return 1
    print(f"【{thread.get('title', '')}】 — {forum}吧")
    print("=" * 40)
    for post in posts[:limit]:
        author = users.get(post.get("author_id"), "")
        floor = post.get("floor", "")
        text = "".join(segment_text(s) for s in post.get("content") or [])
        text = re.sub(r"\s+\n", "\n", text).strip()
        print(f"--- {floor}楼 · {author} ---")
        print(text[:1500])
        print()
    print(f"https://tieba.baidu.com/p/{tid}")
    return 0


def cmd_forum(name, limit):
    data = api_call(
        "/c/f/frs/page",
        {"kw": name, "pn": "1", "rn": "30", "is_good": "0", "q_type": "2"},
    )
    threads = data.get("thread_list") or []
    if not threads:
        print("error: no threads returned (forum name may be wrong)", file=sys.stderr)
        return 1
    print(f"{name}吧 · 当前帖子")
    print("=" * 40)
    seen = set()
    shown = 0
    for t in threads:
        tid = t.get("tid") or t.get("id")
        if not tid or tid in seen:
            continue
        seen.add(tid)
        shown += 1
        author = t.get("author_name") or ""
        replies = t.get("reply_num", "")
        print(f"{shown:>2}. {t.get('title', '')}")
        meta = f"💬 {replies} · https://tieba.baidu.com/p/{tid}"
        if author:
            meta = f"{author} · " + meta
        print(f"    {meta}")
        if shown >= limit:
            break
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read public Tieba threads without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("thread", help="read a thread")
    p.add_argument("ref", help="thread id or URL")
    p.add_argument("--limit", type=int, default=10, help="max posts (default 10)")
    p = sub.add_parser("forum", help="list a forum's threads")
    p.add_argument("name", help="forum name, e.g. python")
    p.add_argument("--limit", type=int, default=15)
    args = ap.parse_args(argv)

    try:
        if args.cmd == "thread":
            rc = cmd_thread(args.ref, args.limit)
        else:
            rc = cmd_forum(args.name, args.limit)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except (urllib.error.URLError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
