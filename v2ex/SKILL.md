---
name: v2ex-reader
description: Read V2EX hot and latest topics (V2EX 热门/最新主题) — what Chinese developers and tech workers are discussing right now — with no login. Use when the user asks what is hot on V2EX or wants the pulse of the Chinese tech community.
---

# V2EX Reader

Reads V2EX through its public JSON API (v2ex.com/api). No login,
no token.

## Usage

```bash
python3 read_v2ex.py hot               # today's hot topics (10)
python3 read_v2ex.py latest --limit 20 # newest topics
```

## Output

A numbered list: topic title, node (board) name, author handle,
reply count, and topic URL.

## Limits

- Topic lists only in this version — individual replies are not
  fetched.
- The public API is rate-limited per IP; on refusal the script
  reports the HTTP status instead of printing junk.
