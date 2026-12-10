---
name: toutiao-reader
description: Read the Toutiao hot board (今日头条热榜) — the most-read news topics in China right now, with heat values — with no login. Use when the user asks what is hot on Toutiao or wants today's top Chinese news.
---

# Toutiao Reader

Reads the hot board through the public endpoint behind
toutiao.com. No login, no token.

## Usage

```bash
python3 read_toutiao.py hot            # top 20
python3 read_toutiao.py hot --limit 50 # the full board
```

## Output

A numbered chart: rank, headline, heat value, and the topic URL.

## Limits

- Hot board only in this version — article bodies are not fetched.
- Anonymous access may be rate-limited; on refusal the script
  reports the HTTP status instead of printing junk.
