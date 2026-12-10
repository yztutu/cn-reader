#!/usr/bin/env python3
"""Read the Toutiao hot board (今日头条热榜) — no login.

Usage:
    python3 read_toutiao.py hot            # current hot board
    python3 read_toutiao.py hot --limit 30

Uses the public hot-board endpoint behind toutiao.com. Only
publicly visible content is read. Exit code 0 on success, 1 on
failure (message on stderr).
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

UA = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
)
ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def cmd_hot(limit):
    data = fetch_json("https://www.toutiao.com/hot-event/hot-board/?origin=toutiao_pc")
    items = data.get("data") or []
    if not items:
        print("error: Toutiao hot board came back empty", file=sys.stderr)
        return 1
    print("今日头条热榜 Toutiao Hot Board")
    print("=" * 40)
    for i, item in enumerate(items[:limit], 1):
        title = (item.get("Title") or "").strip()
        hot = item.get("HotValue") or ""
        print(f"{i:>2}. {title}  ({hot})" if hot else f"{i:>2}. {title}")
        url = (item.get("Url") or "").split("?")[0]
        if url:
            print(f"    {url}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read the Toutiao hot board without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("hot", help="show the current hot board")
    p.add_argument("--limit", type=int, default=20)
    args = ap.parse_args(argv)

    try:
        rc = cmd_hot(args.limit)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except urllib.error.HTTPError as exc:
        print(f"error: Toutiao refused the request (HTTP {exc.code})", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"error: network failure: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
