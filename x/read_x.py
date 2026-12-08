#!/usr/bin/env python3
"""Read a public X (Twitter) post or long-form article — no login, no API key.

Data comes from the public FxTwitter API (https://api.fxtwitter.com),
the same public endpoint family that powers link embeds. Only content
that is publicly visible on X can be read.

Usage:
    python3 read_x.py https://x.com/<user>/status/<id>
    python3 read_x.py https://twitter.com/<user>/status/<id>
    python3 read_x.py --user jack --id 20
    python3 read_x.py <url> --json        # machine-readable output

Exit code 0 on success, 1 on any failure (message on stderr).
"""

import argparse
import json
import re
import sys
import urllib.error
import urllib.request

API_BASE = "https://api.fxtwitter.com"
UA = "Mozilla/5.0 (compatible; cn-reader/1.0)"

ATTRIBUTION = "— via cn-reader · github.com/yztutu/cn-reader"


def fetch_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def parse_post_ref(text):
    """Accept a post URL or 'user/id' and return (user, post_id)."""
    m = re.search(r"(?:x\.com|twitter\.com)/([^/\s]+)/status/(\d+)", text)
    if m:
        return m.group(1), m.group(2)
    m = re.fullmatch(r"@?([\w]+)/(\d+)", text.strip())
    if m:
        return m.group(1), m.group(2)
    return None, None


def article_text(tweet):
    """Flatten an X long-form article into plain text, or return None."""
    art = tweet.get("article")
    if not art:
        return None
    content = art.get("content") or {}
    blocks = content.get("blocks") or []
    lines = []
    title = art.get("title")
    if title:
        lines.append(title)
        lines.append("")
    for block in blocks:
        text = (block.get("text") or "").strip()
        if text:
            lines.append(text)
    return "\n".join(lines) if lines else None


def summarize(tweet):
    author = tweet.get("author") or {}
    out = {
        "author": author.get("name", ""),
        "handle": "@" + author.get("screen_name", ""),
        "created_at": tweet.get("created_at", ""),
        "text": tweet.get("text", ""),
        "article": article_text(tweet),
        "likes": tweet.get("likes", 0),
        "reposts": tweet.get("retweets", 0),
        "replies": tweet.get("replies", 0),
        "views": tweet.get("views") or 0,
        "media": [],
        "quote": None,
        "url": tweet.get("url", ""),
    }
    media = tweet.get("media") or {}
    for photo in media.get("photos") or []:
        if photo.get("url"):
            out["media"].append(photo["url"])
    for video in media.get("videos") or []:
        if video.get("url"):
            out["media"].append(video["url"])
    quote = tweet.get("quote")
    if quote:
        qa = quote.get("author") or {}
        out["quote"] = {
            "author": qa.get("name", ""),
            "handle": "@" + qa.get("screen_name", ""),
            "text": quote.get("text", ""),
        }
    return out


def render(info):
    lines = []
    lines.append(f"{info['author']} ({info['handle']}) · {info['created_at']}")
    lines.append("")
    body = info["article"] if info["article"] else info["text"]
    lines.append(body)
    if info["quote"]:
        q = info["quote"]
        lines.append("")
        lines.append(f"> Quoting {q['author']} ({q['handle']}): {q['text']}")
    if info["media"]:
        lines.append("")
        lines.append("Media:")
        for url in info["media"]:
            lines.append(f"  {url}")
    lines.append("")
    lines.append(
        f"♥ {info['likes']}  🔁 {info['reposts']}  💬 {info['replies']}  👁 {info['views']}"
    )
    if info["url"]:
        lines.append(info["url"])
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Read a public X post without login.")
    ap.add_argument("ref", nargs="?", help="post URL, e.g. https://x.com/jack/status/20")
    ap.add_argument("--user", help="author handle (use together with --id)")
    ap.add_argument("--id", help="numeric post id (use together with --user)")
    ap.add_argument("--json", action="store_true", help="print JSON instead of text")
    args = ap.parse_args(argv)

    user, post_id = None, None
    if args.ref:
        user, post_id = parse_post_ref(args.ref)
    if args.user and args.id:
        user, post_id = args.user.lstrip("@"), args.id
    if not user or not post_id:
        ap.error("give a post URL, or --user and --id")

    api_url = f"{API_BASE}/{user}/status/{post_id}"
    try:
        data = fetch_json(api_url)
    except urllib.error.URLError as exc:
        print(f"error: cannot reach the public API: {exc}", file=sys.stderr)
        return 1
    if data.get("code") != 200 or "tweet" not in data:
        print(
            f"error: post not available (API code {data.get('code')}: "
            f"{data.get('message', 'unknown')})",
            file=sys.stderr,
        )
        return 1

    info = summarize(data["tweet"])
    if args.json:
        print(json.dumps(info, ensure_ascii=False, indent=2))
    else:
        print(render(info))
        print(ATTRIBUTION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
