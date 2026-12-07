---
name: tieba-reader
description: Read public Baidu Tieba (百度贴吧) threads and forum thread lists with no login. Use when the user shares a tieba.baidu.com thread link, gives a thread id, or asks what is being discussed in a Tieba forum.
---

# Tieba Reader

Reads Tieba through the platform's public client API
(c.tieba.baidu.com) — the same API the mobile app uses for public
browsing — because the normal web pages refuse most script visitors.
Requests carry the client API's public request signature, computed
locally; no account is involved.

## Usage

```bash
python3 read_tieba.py thread 6259173929            # or a full /p/<id> URL
python3 read_tieba.py thread <id> --limit 30       # more floors
python3 read_tieba.py forum python                 # a forum's current threads
```

## Output

- `thread`: thread title, forum name, then each post by floor number
  with the author's display name and text (images / videos are marked
  as [图片] / [视频] placeholders).
- `forum`: ranked thread titles with reply counts and links.

## Limits

- First page of a thread only (30 posts max per call).
- Deleted or审核中 (under review) threads return an API error, which
  the script reports.
- Rich media is not downloaded; text and placeholders only.
