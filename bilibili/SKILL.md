---
name: bilibili-reader
description: Read public Bilibili (哔哩哔哩 / B站) content with no login — video details and stats, top comments, the popular chart, and keyword search. Use when the user shares a bilibili.com video link or BV id, asks about a Bilibili video, or wants to search Bilibili.
---

# Bilibili Reader

Reads Bilibili's public web API. Some endpoints require the platform's
public "wbi" request signature; the script computes it locally from
values the platform itself publishes (the nav endpoint) — no account,
no credentials.

## Usage

```bash
python3 read_bilibili.py video BV1QjkDzQEoq        # or a full video URL
python3 read_bilibili.py comments BV1QjkDzQEoq     # top comments
python3 read_bilibili.py popular                   # popular right now
python3 read_bilibili.py search "周杰伦"            # keyword search
```

Add `--limit N` to comments / popular / search to change list sizes.

## Output

- `video`: title, uploader, publish date, duration, view / danmaku /
  like / coin / favorite / share counts, description, canonical URL.
- `comments`: commenter name, like count and text, hottest first.
- `popular` / `search`: ranked lists with title, uploader, view count
  and BV id.

## Limits

- Public videos only; members-only or region-locked videos may return
  an API error, which the script reports.
- Comments are the first page of top comments, not the full thread.
- Danmaku content itself is not fetched (counts only).
