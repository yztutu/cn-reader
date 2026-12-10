# cn-reader

[![PyPI](https://img.shields.io/pypi/v/cn-reader)](https://pypi.org/project/cn-reader/)
[![GitHub stars](https://img.shields.io/github/stars/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/network/members)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](#)
[![Last commit](https://img.shields.io/github/last-commit/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/commits)
[![Issues](https://img.shields.io/github/issues/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/issues)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-ff69b4.svg)](https://github.com/yztutu/cn-reader/pulls)

![X](https://img.shields.io/badge/X-supported-000000?logo=x&logoColor=white)
![Weibo](https://img.shields.io/badge/%E5%BE%AE%E5%8D%9A-supported-E6162D)
![Bilibili](https://img.shields.io/badge/Bilibili-supported-00A1D6?logo=bilibili&logoColor=white)
![Tieba](https://img.shields.io/badge/%E8%B4%B4%E5%90%A7-supported-3388FF)
![Zhihu](https://img.shields.io/badge/%E7%9F%A5%E4%B9%8E-supported-0066FF)

**Give your AI assistant eyes on Chinese platforms.**
Read public content from **X, Weibo, Bilibili, Tieba and Zhihu** — no login, no API keys, zero dependencies (pure Python standard library).

让你的 AI 助手读懂中文平台：免登录读取 X、微博、B站、贴吧、知乎的公开内容。中文说明见 [README.zh-CN.md](README.zh-CN.md)。

AI assistants can browse Reddit and YouTube out of the box, but the
Chinese internet — where a billion people actually talk — is a blind
spot. cn-reader fills it with one small, honest tool per platform:
each folder is a self-contained **skill** (`SKILL.md` for the agent +
one runnable script), so an agent can pick up exactly the platform it
needs.

## One-line install — copy this to your AI assistant

```text
Install the cn-reader skills from https://github.com/yztutu/cn-reader, check which platforms work, then show me today's Weibo hot search.
```

Works with Claude Code and any harness that reads `SKILL.md` files. No login, no API keys, no pip installs — Python 3.9+ only.

## Demo (real output, captured 2026-12-08)

Read an X post:

```text
$ python3 x/read_x.py https://x.com/jack/status/20
jack (@jack) · Tue Mar 21 20:50:14 +0000 2006

just setting up my twttr

♥ 327738  🔁 126129  💬 19254  👁 0
https://x.com/jack/status/20
```

Weibo hot search （热搜榜）:

```text
$ python3 weibo/read_weibo.py hot --limit 5
微博热搜榜 Weibo Hot Search
========================================
 1. 纽约法官安慰17岁杀人嫌犯  (889028)  [热]
 2. 美国华人处境  (665501)
 3. 文化中国行大雪节气  (521450)
 4. 鸿星尔克重新定义零重力跑鞋  (458476)  [重磅]
 5. 肩颈不舒服试试靠墙拉伸  (190005)
```

Bilibili popular chart:

```text
$ python3 bilibili/read_bilibili.py popular --limit 3
B站热门 Bilibili Popular
========================================
 1. 感激相遇，家人们有缘再见！
    李白给__ · ▶ 97.6万 · BV1QjkDzQEoq
 2. 两个多月调查，终于取得证据
    渔猎齐哥 · ▶ 30.9万 · BV1TUkQzSErX
 3. “会不会有点隐晦了”
    -柠萌菌- · ▶ 91.5万 · BV1ssCuzFEBf
```

Tieba forum threads:

```text
$ python3 tieba/read_tieba.py forum python --limit 3
python吧 · 当前帖子
========================================
 1. 视为广告帖以及交易帖的一些机制
    💬 4 · https://tieba.baidu.com/p/8641225222
 2. 资源导航
    💬 13 · https://tieba.baidu.com/p/8651017931
 3. 求助，我完全看不懂，可以帮帮我吗？请你喝小甜水
    💬 4 · https://tieba.baidu.com/p/11267612995
```

Zhihu hot list:

```text
$ python3 zhihu/read_zhihu.py hot --limit 2
知乎热榜 Zhihu Hot List
========================================
 1. 如何看视频博主「无穷小亮的科普日常」所讨论的「基围虾」问题？  243 万热度
    【网络热传生物鉴定 第66期】普通南美对虾能不能叫基围虾？…
    https://www.zhihu.com/question/2113016033703368335
 2. 独居老人收到上百个到付包裹，被骗4万多，顺丰明知商家「坑老」仍承接业务，暴露了哪些问题？该如何维权？  218 万热度
    3.33元。这是广东一位85岁老人银行卡里剩下的全部。…
    https://www.zhihu.com/question/2113276539303487391
```

## Platforms & status

| Platform | What you can read | Status |
|---|---|---|
| X (Twitter) | Single posts + long-form Articles: full text, author, stats, media links | ✅ Verified |
| Weibo 微博 | Hot-search chart （热搜榜） | ✅ Verified |
| Weibo 微博 | Single posts | ⚠️ Limited — Weibo's browser visitor check blocks scripts (see weibo/SKILL.md) |
| Bilibili B站 | Video info & stats, top comments, popular chart, keyword search | ✅ Verified |
| Tieba 贴吧 | Thread posts (by floor, with authors), forum thread lists | ✅ Verified |
| Zhihu 知乎 | Hot list （热榜） with heat values and excerpts | ✅ Verified |
| Xiaohongshu 小红书 | — | ❌ Not supported: public reading requires a login session |

Every script was run against the live platform before release; the
outputs above are real. Anything that does not work says so, in the
docs and in the script's own error message.

## Install

Requirements: Python 3.9+ only. No pip installs, no keys, no accounts.

```bash
git clone https://github.com/yztutu/cn-reader.git
```

**Use as agent skills** (Claude Code and compatible harnesses): copy
or symlink the platform folders into your skills directory, e.g.

```bash
cp -r cn-reader/x cn-reader/weibo cn-reader/bilibili \
      cn-reader/tieba cn-reader/zhihu ~/.claude/skills/
```

Each folder's `SKILL.md` tells the agent what the skill does, when to
use it, and — just as important — its limits.

**Use as plain scripts**: run any script directly, e.g.
`python3 bilibili/read_bilibili.py search "周杰伦"`.

## Usage

```bash
# X — a post or a long-form article
python3 x/read_x.py https://x.com/<user>/status/<id>

# Weibo — what is trending in China right now
python3 weibo/read_weibo.py hot

# Bilibili — video details, top comments, popular, search
python3 bilibili/read_bilibili.py video BV1QjkDzQEoq
python3 bilibili/read_bilibili.py comments BV1QjkDzQEoq
python3 bilibili/read_bilibili.py popular
python3 bilibili/read_bilibili.py search "周杰伦"

# Tieba — read a thread, or list a forum's threads
python3 tieba/read_tieba.py thread 6259173929
python3 tieba/read_tieba.py forum python

# Zhihu — the hot list
python3 zhihu/read_zhihu.py hot
```

Plain-text output ends with a one-line cn-reader attribution (`— via cn-reader · github.com/yztutu/cn-reader`) so shared results link back; `--json` output stays clean.

## How it works

Each platform exposes *some* public surface; the scripts use exactly
that, and nothing else:

- **X** — the public FxTwitter API that powers link embeds.
- **Weibo** — the public hot-search sidebar endpoint.
- **Bilibili** — the public web API, including its public "wbi"
  request signature, computed locally from values the platform itself
  publishes.
- **Tieba** — the public client API the mobile app uses for anonymous
  browsing (the web pages refuse most script visitors).
- **Zhihu** — the app-side public hot-list endpoint.

One platform failing never takes the others down: every tool is an
independent script with no shared state.

## Roadmap

- Zhihu: individual answers and article reading
- Weibo: single posts, if a script-passable public route reappears
- Xiaohongshu: only if a no-login public route exists — no credential
  tricks, ever
- Douyin: public video info, under evaluation

## Disclaimer

cn-reader reads **publicly visible content only** — the same content
any visitor could see. It does not log in, does not bypass paywalls or
access controls, and does not collect personal data. Use it for
personal reading, research and agent assistance; respect each
platform's terms of service and your local laws. Platform interfaces
change without notice; when one breaks, the script will say so.

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=yztutu/cn-reader&type=Date)](https://star-history.com/#yztutu/cn-reader&Date)

## License

MIT — see [LICENSE](LICENSE).
