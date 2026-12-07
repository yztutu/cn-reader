---
name: weibo-reader
description: Read Weibo's live hot-search chart (微博热搜榜) with no login. Use when the user asks what is trending on Weibo / in China right now, or wants the current hot topics list.
---

# Weibo Reader

Reads Weibo's public hot-search chart — the ranked list of topics
China is talking about right now, with heat values and labels
（热 / 新 / 沸 …).

## Usage

```bash
python3 read_weibo.py hot              # top 20
python3 read_weibo.py hot --limit 50   # up to the full chart
python3 read_weibo.py post <id-or-url> # single post — currently limited
```

## Output

A numbered chart: rank, topic, heat value, and label when present.

## Limits — read this before promising a single post

- The hot-search chart works anonymously and is the reliable feature.
- **Single posts are currently blocked**: Weibo moved individual
  posts behind its browser "visitor system", which requires a
  JavaScript-computed browser fingerprint that a plain script cannot
  produce. The `post` command detects this and reports the limitation
  instead of returning junk. Do not claim you read a Weibo post with
  this tool; if the user has the post open in a browser, read it from
  the page instead.
