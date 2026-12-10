#!/usr/bin/env python3
"""Read the Baidu hot-search chart (百度热搜) — no login.

Usage:
    python3 read_baidu.py hot            # realtime hot-search chart
    python3 read_baidu.py hot --limit 30

Uses the public board API behind top.baidu.com. Only publicly
visible content is read. Exit code 0 on success, 1 on failure
(message on stderr).
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

UA = (
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) "
    "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
)
ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def cmd_hot(limit):
    data = fetch_json("https://top.baidu.com/api/board?platform=wise&tab=realtime")
    cards = (data.get("data") or {}).get("cards") or []
    items = []
    for card in cards:
        content = card.get("content") or []
        # The realtime board nests the list one level deeper.
        if content and isinstance(content[0], dict) and "content" in content[0]:
            items = content[0]["content"]
        elif content:
            items = content
        if items:
            break
    if not items:
        print("error: Baidu hot chart came back empty", file=sys.stderr)
        return 1
    print("百度热搜 Baidu Hot Search")
    print("=" * 40)
    rank = 0
    for item in items:
        word = (item.get("word") or "").strip()
        if not word:
            continue
        rank += 1
        if rank > limit:
            break
        tag = " [置顶]" if item.get("isTop") else ""
        print(f"{rank:>2}. {word}{tag}")
        url = item.get("url") or ""
        if url:
            print(f"    {url}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read the Baidu hot-search chart without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("hot", help="show the realtime hot-search chart")
    p.add_argument("--limit", type=int, default=20)
    args = ap.parse_args(argv)

    try:
        rc = cmd_hot(args.limit)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except urllib.error.HTTPError as exc:
        print(f"error: Baidu refused the request (HTTP {exc.code})", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"error: network failure: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
