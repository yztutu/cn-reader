---
name: baidu-reader
description: Read the Baidu hot-search chart (百度热搜) — what China is searching for right now — with no login. Use when the user asks what is trending on Baidu or wants today's biggest news topics in China.
---

# Baidu Reader

Reads the realtime hot-search chart through the public board API
behind top.baidu.com. No login, no token.

## Usage

```bash
python3 read_baidu.py hot            # top 20
python3 read_baidu.py hot --limit 50 # the full chart
```

## Output

A numbered chart: rank, search term (the pinned official item is
marked [置顶]), and the Baidu search URL for the term.

## Limits

- Hot-search chart only — search result pages are not fetched.
- The chart reflects Baidu's own ranking, including the pinned
  official item at the top.
