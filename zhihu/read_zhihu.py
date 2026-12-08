#!/usr/bin/env python3
"""Read the public Zhihu (知乎) hot list — no login.

Usage:
    python3 read_zhihu.py hot            # today's hot questions chart
    python3 read_zhihu.py hot --limit 30

Zhihu's website API refuses anonymous readers, but the hot list is
also published through the platform's app-side public endpoint
(api.zhihu.com), which this script uses. Only publicly visible
content is read. If the platform refuses a request, the script says
so plainly instead of printing junk.

Exit code 0 on success, 1 on failure (message on stderr).
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request

APP_UA = "ZhihuHybrid com.zhihu.android/Futureve 10.0.0"

ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": APP_UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def question_url(api_url):
    m = re.search(r"questions/(\d+)", api_url or "")
    if m:
        return f"https://www.zhihu.com/question/{m.group(1)}"
    return api_url or ""


def cmd_hot(limit):
    url = f"https://api.zhihu.com/topstory/hot-lists/total?limit={limit}"
    data = fetch_json(url)
    items = data.get("data") or []
    if not items:
        print("error: hot list came back empty", file=sys.stderr)
        return 1
    print("知乎热榜 Zhihu Hot List")
    print("=" * 40)
    for i, item in enumerate(items[:limit], 1):
        target = item.get("target") or {}
        title = target.get("title", "")
        heat = item.get("detail_text", "")
        excerpt = (target.get("excerpt") or "").strip()
        print(f"{i:>2}. {title}  {heat}")
        if excerpt:
            print(f"    {excerpt[:100]}")
        print(f"    {question_url(target.get('url', ''))}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        description="Read the public Zhihu hot list without login."
    )
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("hot", help="show the hot list")
    p.add_argument("--limit", type=int, default=20)
    args = ap.parse_args(argv)

    try:
        rc = cmd_hot(args.limit)
        if rc == 0:
            print(ATTRIBUTION)
        return rc
    except urllib.error.HTTPError as exc:
        print(
            f"error: Zhihu refused the request (HTTP {exc.code}); "
            "anonymous access is rate-limited, try again later",
            file=sys.stderr,
        )
        return 1
    except urllib.error.URLError as exc:
        print(f"error: network failure: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
