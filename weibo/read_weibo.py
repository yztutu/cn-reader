#!/usr/bin/env python3
"""Read public Weibo (微博) content — no login.

Commands:
    python3 read_weibo.py hot                 # current hot-search chart (热搜榜)
    python3 read_weibo.py post <id-or-url>    # one public post (LIMITED, see below)

Only publicly visible content is read. The hot-search chart comes from
Weibo's public sidebar endpoint and works without any account.

Single posts: Weibo now puts individual posts behind its "visitor
system", which demands a browser fingerprint computed by JavaScript.
A plain script cannot pass it, so `post` currently reports that
limitation instead of pretending to work. (If you have a post open in
your browser, your AI assistant can read it from the page instead.)

Exit code 0 on success, 1 on failure (message on stderr).
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request

DESKTOP_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"
)

ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"


def fetch_json(url, referer=None):
    headers = {"User-Agent": DESKTOP_UA}
    if referer:
        headers["Referer"] = referer
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8")
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        raise RuntimeError("platform did not return JSON (likely a login wall)")


def cmd_hot(limit):
    url = "https://weibo.com/ajax/side/hotSearch"
    data = fetch_json(url, referer="https://weibo.com/")
    items = (data.get("data") or {}).get("realtime") or []
    if not items:
        print("error: hot-search list is empty right now", file=sys.stderr)
        return 1
    print("微博热搜榜 Weibo Hot Search")
    print("=" * 40)
    for i, item in enumerate(items[:limit], 1):
        word = item.get("word", "")
        heat = item.get("num", 0)
        label = item.get("label_name") or item.get("icon_desc") or ""
        suffix = f"  [{label}]" if label else ""
        print(f"{i:>2}. {word}  ({heat}){suffix}")
    return 0


def extract_post_id(ref):
    m = re.search(r"weibo\.com/\d+/([A-Za-z0-9]+)", ref)
    if m:
        return m.group(1)
    m = re.search(r"(?:detail|status)/([A-Za-z0-9]+)", ref)
    if m:
        return m.group(1)
    if re.fullmatch(r"[A-Za-z0-9]+", ref.strip()):
        return ref.strip()
    return None


def cmd_post(ref):
    post_id = extract_post_id(ref)
    if not post_id:
        print("error: cannot find a post id in that reference", file=sys.stderr)
        return 1
    url = f"https://weibo.com/ajax/statuses/show?id={post_id}"
    try:
        data = fetch_json(url, referer="https://weibo.com/")
    except RuntimeError:
        data = None
    if not data or "text" not in data:
        print(
            "error: Weibo now requires its browser visitor check for "
            "single posts, so anonymous script access is blocked. "
            "The hot-search chart (hot) works without login.",
            file=sys.stderr,
        )
        return 1
    user = data.get("user") or {}
    text = re.sub(r"<[^>]+>", "", data.get("text", ""))
    print(f"{user.get('screen_name', '')} · {data.get('created_at', '')}")
    print()
    print(text)
    print()
    print(
        f"🔁 {data.get('reposts_count', 0)}  "
        f"💬 {data.get('comments_count', 0)}  "
        f"♥ {data.get('attitudes_count', 0)}"
    )
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read public Weibo content without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_hot = sub.add_parser("hot", help="show the hot-search chart")
    p_hot.add_argument(
        "--limit", type=int, default=20, help="how many entries (default 20)"
    )
    p_post = sub.add_parser("post", help="read one public post (currently limited)")
    p_post.add_argument("ref", help="post id or post URL")
    args = ap.parse_args(argv)

    try:
        if args.cmd == "hot":
            rc = cmd_hot(args.limit)
        else:
            rc = cmd_post(args.ref)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except (urllib.error.URLError, RuntimeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
