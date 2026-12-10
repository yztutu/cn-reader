#!/usr/bin/env python3
"""Read public V2EX topics — no login.

Usage:
    python3 read_v2ex.py hot               # today's hot topics
    python3 read_v2ex.py latest --limit 20 # newest topics

V2EX publishes a public JSON API (v2ex.com/api). Only publicly
visible content is read. Exit code 0 on success, 1 on failure
(message on stderr).
"""

import argparse
import json
import sys
import urllib.error
import urllib.request

UA = "cn-reader (github.com/yztutu/cn-reader)"
ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def render(topics, limit, title):
    if not topics:
        print("error: V2EX returned no topics", file=sys.stderr)
        return 1
    print(title)
    print("=" * 40)
    for i, t in enumerate(topics[:limit], 1):
        node = (t.get("node") or {}).get("title", "")
        member = (t.get("member") or {}).get("username", "")
        print(f"{i:>2}. {t.get('title', '')}")
        print(f"    [{node}] @{member} · {t.get('replies', 0)} replies")
        print(f"    {t.get('url', '')}")
    return 0


def cmd_hot(limit):
    topics = fetch_json("https://www.v2ex.com/api/topics/hot.json")
    return render(topics, limit, "V2EX 热门主题 V2EX Hot Topics")


def cmd_latest(limit):
    topics = fetch_json("https://www.v2ex.com/api/topics/latest.json")
    return render(topics, limit, "V2EX 最新主题 V2EX Latest Topics")


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read public V2EX topics without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("hot", help="today's hot topics")
    p.add_argument("--limit", type=int, default=10)
    p = sub.add_parser("latest", help="newest topics")
    p.add_argument("--limit", type=int, default=20)
    args = ap.parse_args(argv)

    try:
        rc = cmd_hot(args.limit) if args.cmd == "hot" else cmd_latest(args.limit)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except urllib.error.HTTPError as exc:
        print(f"error: V2EX refused the request (HTTP {exc.code})", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"error: network failure: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
