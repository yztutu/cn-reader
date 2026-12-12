# cn-reader（中文说明）

[![PyPI](https://img.shields.io/pypi/v/cn-reader)](https://pypi.org/project/cn-reader/)
[![GitHub stars](https://img.shields.io/github/stars/yztutu/cn-reader)](https://github.com/yztutu/cn-reader/stargazers)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Zero dependencies](https://img.shields.io/badge/dependencies-zero-brightgreen)](#)

**让 AI 助手读懂中文互联网。**
免登录、无需任何密钥、零依赖（纯 Python 标准库），读取 **X、微博、
B站、贴吧、知乎、V2EX、百度热搜、今日头条** 的公开内容。

English: [README.md](README.md)

AI 助手能读 Reddit、能看 YouTube，唯独中文互联网是块盲区——而这里
才是十亿人真正说话的地方。cn-reader 三种用法，任选其一：

- **MCP 服务器**：接进 Claude Desktop、Cursor 等 MCP 客户端，直接问
  "今天中国在热议什么？"
- **命令行**：一个平台一条命令，输出干净的纯文本。
- **技能包**：每个平台一个文件夹（SKILL.md + 一个能直接跑的脚本），
  给 Claude Code 这类助手用。

## 快速开始

```bash
pip install cn-reader        # 或免安装：uvx cn-reader --help
cn-reader weibo hot          # 微博热搜
cn-reader baidu hot          # 百度热搜
cn-reader v2ex hot           # V2EX 热门主题
cn-reader x https://x.com/jack/status/20
```

### MCP 服务器（Claude Desktop / Cursor）

把下面这段加进 MCP 客户端配置（用 uvx 免安装）：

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

Claude Desktop 放进 `claude_desktop_config.json`；Cursor 放进
`.cursor/mcp.json`。然后就能问助手"知乎热榜有什么""帮我看看这个
B站视频"。

### 技能包（Claude Code 等）

把这句话复制给你的 AI 助手：

```text
帮我装好 cn-reader 技能包（https://github.com/yztutu/cn-reader），检查哪些平台能用，然后给我看今天的微博热搜。
```

每个平台文件夹（`x/`、`weibo/`、`bilibili/`、`tieba/`、`zhihu/`、
`v2ex/`、`baidu/`、`toutiao/`）里有一份 SKILL.md 说明何时使用，外加
一个独立脚本。pip 安装后技能包也在包里，`cn-reader skills` 打印目录。

## 能读什么

| 平台 | 命令行 | MCP 工具 | 能读什么 |
|---|---|---|---|
| X | `cn-reader x <url>` | `read_x_post` | 单条帖子 / 长文：作者、正文、数据 |
| 微博 | `cn-reader weibo hot` | `weibo_hot_search` | 热搜榜（带热度值） |
| B站 | `cn-reader bilibili video/search/popular` | `bilibili_video`、`bilibili_search`、`bilibili_popular` | 视频信息、关键词搜索、热门榜 |
| 贴吧 | `cn-reader tieba thread/forum` | `tieba_thread`、`tieba_forum` | 帖子正文与回复、各吧帖子列表 |
| 知乎 | `cn-reader zhihu hot` | `zhihu_hot` | 热榜（带热度值和摘要） |
| V2EX | `cn-reader v2ex hot/latest` | `v2ex_hot` | 热门 / 最新主题 |
| 百度 | `cn-reader baidu hot` | `baidu_hot` | 实时热搜榜 |
| 头条 | `cn-reader toutiao hot` | `toutiao_hot` | 热榜（带热度值） |

`cn-reader <平台> --help` 看各平台选项。只读公开内容；平台拒绝匿名
请求时，工具会如实报错，不会打印垃圾。

## 真实输出示例

2026-12-10 实测抓取（仅截断行数）：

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
$ cn-reader baidu hot --limit 3
百度热搜 Baidu Hot Search
========================================
 1. 中央经济工作会议在北京举行 [置顶]
 2. 中央定调生育政策
 3. 中央明确明年继续提高养老金
```

## 和别的工具有什么区别

- **免账号、免密钥、免 cookie**：很多中文平台读取工具要登录态或
  API 密钥；cn-reader 只读已经公开的内容，不用注册，也没有可泄露的东西。
- **专为中文互联网而做**：微博、知乎、B站、贴吧、V2EX、百度热搜、
  今日头条，外加 X，一个工具读完，不用拼八个爬虫。
- **一次安装，三种用法**：同一个包既是给 Claude Desktop / Cursor 的
  MCP 服务器，也是命令行工具，还是给 Claude Code 这类助手的技能包。
- **零依赖**：纯 Python 标准库，干净机器上 `uvx cn-reader mcp`
  直接能跑，不用编译任何东西。
- **限制写在明处**：平台拒绝匿名访问时，输出会如实说明（见下），
  不返回空结果，更不编造。

如果 cn-reader 帮你的助手读到了以前读不到的东西，点个 star
能帮更多人找到它。

## 如实说明的限制

- **只读公开内容**：免登录、无 cookie、不碰隐私数据，需要账号的
  内容不在范围内。
- **匿名访问有平台限流**：同一 IP 用得太猛会被临时拒绝，工具会报
  HTTP 状态码；等一等再试，别硬刷。
- **微博单条帖子**目前被平台的匿名访问墙挡住，热搜榜可用；工具
  输出里会明说，不藏着。
- **小红书**不支持：公开读取需要登录态。
- 平台接口会变，坏了就在这里修；欢迎提 issue 和 PR。

## 开发

Python 3.9+，零依赖。每个平台脚本也能在仓库里独立运行
（`python3 weibo/read_weibo.py hot`）。见
[CONTRIBUTING.md](CONTRIBUTING.md) 与 [CHANGELOG.md](CHANGELOG.md)。

## 许可证

[MIT](LICENSE)
