# cn-reader

[![PyPI](https://img.shields.io/pypi/v/cn-reader)](https://pypi.org/project/cn-reader/)
[![GitHub stars](https://img.shields.io/github/stars/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](#)
[![Last commit](https://img.shields.io/github/last-commit/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/commits)
[![Issues](https://img.shields.io/github/issues/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/issues)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)](https://github.com/yztutu/cn-reader/pulls)

![X](https://img.shields.io/badge/X-supported-000000?logo=x&logoColor=white)
![Weibo](https://img.shields.io/badge/%E5%BE%AE%E5%8D%9A-supported-E6162D)
![Bilibili](https://img.shields.io/badge/Bilibili-supported-00A1D6?logo=bilibili&logoColor=white)
![Tieba](https://img.shields.io/badge/%E8%B4%B4%E5%90%A7-supported-3388FF)
![Zhihu](https://img.shields.io/badge/%E7%9F%A5%E4%B9%8E-supported-0066FF)
![V2EX](https://img.shields.io/badge/V2EX-supported-333333)
![Baidu](https://img.shields.io/badge/%E7%99%BE%E5%BA%A6%E7%83%AD%E6%90%9C-supported-306EFF)
![Toutiao](https://img.shields.io/badge/%E4%BB%8A%E6%97%A5%E5%A4%B4%E6%9D%A1-supported-F04142)

**Read the Chinese internet from your AI assistant.**
让 AI 助手读懂中文互联网 — public content from **X, Weibo, Bilibili,
Tieba, Zhihu, V2EX, Baidu and Toutiao**, with **no login and no API
keys**. Zero dependencies, pure Python standard library.

中文说明见 [README.zh-CN.md](README.zh-CN.md)。

AI assistants can browse Reddit and YouTube out of the box, but the
Chinese internet — where a billion people actually talk — is a blind
spot: the content sits behind platforms your assistant has never heard
of, and most readers demand an account or an API key. cn-reader fills
the gap three ways, pick whichever fits your setup:

- **MCP server** — plug it into Claude Desktop, Cursor, or any MCP
  client and ask "what's trending in China right now?"
- **CLI** — one command per platform, readable plain-text output.
- **Agent skills** — each platform folder is a self-contained skill
  (`SKILL.md` + one runnable script) for harnesses like Claude Code.

## Quick start

```bash
pip install cn-reader        # or: uvx cn-reader --help  (no install)
cn-reader weibo hot          # Weibo hot-search chart
cn-reader baidu hot          # Baidu hot search
cn-reader v2ex hot           # V2EX hot topics
cn-reader x https://x.com/jack/status/20
```

### MCP server (Claude Desktop / Cursor)

Add to your MCP client config — no install needed with `uvx`:

```json
{
  "mcpServers": {
    "cn-reader": {
      "command": "uvx",
      "args": ["cn-reader", "mcp"]
    }
  }
}
```

Claude Desktop: put this in `claude_desktop_config.json`.
Cursor: put this in `.cursor/mcp.json` (project) or `~/.cursor/mcp.json`.
Then ask your assistant things like *"What's on the Zhihu hot list?"* or
*"Read this Bilibili video for me"*.

### Agent skills (Claude Code and friends)

Copy this to your AI assistant:

```text
Install the cn-reader skills from https://github.com/yztutu/cn-reader, check which platforms work, then show me today's Weibo hot search.
```

Each platform folder (`x/`, `weibo/`, `bilibili/`, `tieba/`, `zhihu/`,
`v2ex/`, `baidu/`, `toutiao/`) contains a `SKILL.md` describing when to
use it and one standalone script. Installed via pip, the skills live in
the package too — `cn-reader skills` prints the directory.

## What it can read

| Platform | CLI | MCP tool | What you get |
|---|---|---|---|
| X | `cn-reader x <url>` | `read_x_post` | Post or long-form article: author, text, counts |
| Weibo 微博 | `cn-reader weibo hot` | `weibo_hot_search` | Hot-search chart with heat values |
| Bilibili | `cn-reader bilibili video/search/popular` | `bilibili_video`, `bilibili_search`, `bilibili_popular` | Video details, keyword search, popular chart |
| Tieba 贴吧 | `cn-reader tieba thread/forum` | `tieba_thread`, `tieba_forum` | Thread posts & replies, forum thread lists |
| Zhihu 知乎 | `cn-reader zhihu hot` | `zhihu_hot` | Hot list with heat values and excerpts |
| V2EX | `cn-reader v2ex hot/latest` | `v2ex_hot` | Hot and latest topics from the Chinese dev community |
| Baidu 百度 | `cn-reader baidu hot` | `baidu_hot` | Realtime hot-search chart |
| Toutiao 头条 | `cn-reader toutiao hot` | `toutiao_hot` | Hot board with heat values |

Run `cn-reader <platform> --help` for options. Everything reads only
publicly visible content; if a platform refuses an anonymous request,
the tool says so plainly instead of printing junk.

## Real output

Captured 2026-12-10, unedited except line trimming:

```text
$ cn-reader toutiao hot --limit 3
今日头条热榜 Toutiao Hot Board
========================================
 1. 适当提高退休人员基本养老金  (20600621)
    https://www.toutiao.com/trending/7716920605758373930/
 2. 纽约华人靠不好惹的穿搭默默自保  (18640212)
    https://www.toutiao.com/trending/7717671110951341604/
 3. 25年来中国“朋友圈”越来越大  (16866362)
    https://www.toutiao.com/article/7717603121920311851
```

```text
$ cn-reader v2ex hot --limit 2
V2EX 热门主题 V2EX Hot Topics
========================================
 1. 你们公司有这样的人吗
    [职场话题] @zookao · 159 replies
    https://www.v2ex.com/t/1263560
 2. 为啥我在 V2EX 逛了这么久, 没有人向我主动推荐 WD-40 ?
    [分享发现] @sdjl · 101 replies
    https://www.v2ex.com/t/1263521
```

```text
$ cn-reader x https://x.com/jack/status/20
jack (@jack) · Tue Mar 21 20:50:14 +0000 2006

just setting up my twttr

♥ 327738  🔁 126129  💬 19254
https://x.com/jack/status/20
```

## How it's different

- **No account, no key, no cookies** — most Chinese-platform readers
  need a login session or an API key; cn-reader only reads what is
  already public, so there is nothing to register and nothing to leak.
- **Built for the Chinese internet, not adapted to it** — Weibo, Zhihu,
  Bilibili, Tieba, V2EX, Baidu and Toutiao hot lists and posts, plus X,
  in one tool instead of eight separate scrapers.
- **Three ways in, one install** — the same package is an MCP server
  for Claude Desktop / Cursor, a plain CLI, and a set of agent skills
  for Claude Code style harnesses.
- **Zero dependencies** — pure Python standard library, so
  `uvx cn-reader mcp` works on a clean machine with nothing to build.
- **Honest about limits** — when a platform refuses anonymous access,
  the output says so (see below) instead of returning empty or
  fabricated results.

If cn-reader helped your assistant read something it could not read
before, a star helps other people find it.

## Honest limits

- **Public content only.** No login, no cookies, no private data — by
  design. Anything that needs an account is out of scope.
- **Anonymous access is rate-limited by the platforms.** Heavy use from
  one IP can get refused for a while; the tools report the HTTP status
  instead of failing silently. Wait and retry rather than hammering.
- **Weibo single posts** are currently limited by the platform's
  anonymous-access wall; the hot-search chart works. This is stated in
  the tool output, not hidden.
- **Xiaohongshu （小红书）** is not supported: public reading there
  requires a login session.
- Platform endpoints change without notice. When one breaks, the fix
  lands here — issues and PRs welcome.

## Development

Python 3.9+, zero dependencies. Each platform script also runs
standalone from the repo (`python3 weibo/read_weibo.py hot`). See
[CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md).

## License

[MIT](LICENSE)
