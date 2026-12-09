# cn-reader（中文说明）

**让你的 AI 助手读懂中文平台。**
免登录、无需任何密钥、零依赖（纯 Python 标准库），读取 **X、微博、B站、贴吧、知乎** 的公开内容。

English: [README.md](README.md)

AI 助手能读 Reddit、能看 YouTube，唯独中文互联网是块盲区——而这里
才是十亿人真正说话的地方。cn-reader 就是来补这块的：一个平台一个
小工具，每个文件夹都是一个自包含的**技能包**（给助手看的 SKILL.md
+ 一个能直接跑的脚本），助手需要哪个平台就装哪个。

## 一句话安装——复制给你的 AI 助手

```text
帮我装好 cn-reader 技能包（https://github.com/yztutu/cn-reader），检查哪些平台能用，然后给我看今天的微博热搜。
```

支持 Claude Code 等能读 SKILL.md 的助手。免登录、无密钥、不用 pip，只需 Python 3.9+。

## 能干什么（全部实测过）

| 平台 | 能读什么 | 状态 |
|---|---|---|
| X（推特） | 单条帖子 + 长文 Article：全文、作者、数据、媒体链接 | ✅ 已实测 |
| 微博 | 热搜榜 | ✅ 已实测 |
| 微博 | 单条帖子 | ⚠️ 受限：微博把单帖放在浏览器访客验证后面，脚本过不去（详见 weibo/SKILL.md） |
| B站 | 视频信息与数据、热门评论、热门榜、关键词搜索 | ✅ 已实测 |
| 贴吧 | 帖子正文（按楼层、带作者）、各吧帖子列表 | ✅ 已实测 |
| 知乎 | 热榜（带热度值和摘要） | ✅ 已实测 |
| 小红书 | — | ❌ 不支持：公开读取需要登录态 |

主 README 里的演示输出都是 2026-12-08 真实跑出来的结果。做不到的
就明说做不到——文档里写清、脚本报错时也说清，绝不糊弄。

## 安装

只需要 Python 3.9 以上，不用 pip 装任何东西，不用注册、不用密钥。

```bash
git clone https://github.com/yztutu/cn-reader.git
```

**当技能包用**（Claude Code 等支持技能的助手）：把平台文件夹复制
到技能目录，例如：

```bash
cp -r cn-reader/x cn-reader/weibo cn-reader/bilibili \
      cn-reader/tieba cn-reader/zhihu ~/.claude/skills/
```

**当普通脚本用**：直接跑，例如
`python3 bilibili/read_bilibili.py search "周杰伦"`。

## 用法速查

```bash
python3 x/read_x.py https://x.com/<用户>/status/<帖子号>   # X 帖子/长文
python3 weibo/read_weibo.py hot                            # 微博热搜
python3 bilibili/read_bilibili.py video BV1QjkDzQEoq       # B站视频信息
python3 bilibili/read_bilibili.py comments BV1QjkDzQEoq    # B站热门评论
python3 bilibili/read_bilibili.py popular                  # B站热门榜
python3 bilibili/read_bilibili.py search "周杰伦"           # B站搜索
python3 tieba/read_tieba.py thread 6259173929              # 贴吧帖子
python3 tieba/read_tieba.py forum python                   # 某吧帖子列表
python3 zhihu/read_zhihu.py hot                            # 知乎热榜
```

纯文本输出末尾会附上一行 cn-reader 署名（`— via cn-reader · github.com/yztutu/cn-reader`），分享出去的结果能回链到本仓库；`--json` 输出保持干净、无署名。

## 原理

每个平台都留有对公开访客开放的口子，脚本只用这些口子，不多走一步：

- **X**：链接预览用的公开 FxTwitter 接口
- **微博**：公开的热搜榜接口
- **B站**：公开 Web 接口；需要的 wbi 签名用平台自己公开的值在本地算
- **贴吧**：手机客户端给匿名访客用的公开接口（网页版对脚本访客基本全挡）
- **知乎**：App 侧公开的热榜接口

每个工具互相独立，一个平台挂了不影响其他平台。

## 路线图

- 知乎：单个回答、文章读取
- 微博：单帖——如果以后出现脚本能走的公开路线
- 小红书：只有出现免登录公开路线才做，绝不碰凭证套路
- 抖音：公开视频信息，评估中

## 声明

本工具只读**公开可见**的内容，就是任何访客打开页面能看到的东西。
不登录、不绕付费墙和访问控制、不收集个人数据。请用于个人阅读、
研究和助手辅助，并遵守各平台的服务条款和当地法律。平台接口随时
可能变动，坏了脚本会直说。

## 许可证

MIT，见 [LICENSE](LICENSE)。
