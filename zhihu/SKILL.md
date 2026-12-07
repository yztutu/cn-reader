---
name: zhihu-reader
description: Read Zhihu's public hot list (知乎热榜) — the top questions in China right now, with heat values — with no login. Use when the user asks what is hot on Zhihu or what big questions are being discussed in China.
---

# Zhihu Reader

Reads the Zhihu hot list through the platform's app-side public
endpoint (api.zhihu.com). The website API refuses anonymous readers;
the app-side endpoint still publishes the chart publicly.

## Usage

```bash
python3 read_zhihu.py hot              # top 20
python3 read_zhihu.py hot --limit 50   # the full chart
```

## Output

A numbered chart: rank, question title, heat label (e.g. 243 万热度）,
a short excerpt, and the question URL.

## Limits

- Hot list only in this version — individual answers are not fetched.
- Anonymous access is rate-limited by the platform; on refusal the
  script reports the HTTP status instead of printing junk. Wait and
  retry rather than hammering.
