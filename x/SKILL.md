---
name: x-reader
description: Read a public X (Twitter) post or long-form article from its URL — full text, author, stats and media links — with no login and no API key. Use when the user shares an x.com / twitter.com link, pastes a post ID, or asks what a specific post says.
---

# X Reader

Reads public X posts through the public FxTwitter API (the same public
endpoint family that powers link embeds). Works for normal posts and
for long-form X Articles, whose full text is reassembled from the
article blocks.

## Usage

```bash
python3 read_x.py https://x.com/<user>/status/<id>
python3 read_x.py --user jack --id 20
python3 read_x.py <url> --json   # machine-readable output
```

## Output

Plain text: author and handle, timestamp, full post text (or full
article text), quoted post if any, media URLs, then like / repost /
reply / view counts and the canonical URL. With `--json`, the same
fields as a JSON object.

## Limits

- Public posts only. Deleted, protected or age-gated posts return an
  error from the API and the script reports it.
- View counts are occasionally missing on older posts (shown as 0).
- No timelines, no search, no replies thread — single posts only.
