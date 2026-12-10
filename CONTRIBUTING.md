# Contributing to cn-reader

Thanks for helping make cn-reader better. cn-reader is a set of Claude Code
skills that read public content from X, Weibo, Bilibili, Tieba, and Zhihu —
no login, no API keys, zero dependencies. Contributions that keep it that way
are the most welcome.

## Ways to help

- **Report a broken platform**: platform endpoints change often. If a skill
  stops returning content, open an issue with the platform, the type of URL
  or query you tried, the exact command, and the output you got.
- **Request a platform**: tell us which platform and what public content you
  want to read (hot lists, posts, comments). Note that login-only content is
  out of scope.
- **Improve the docs**: clearer install steps, better examples, and honest
  notes about limitations are always useful.
- **Fix a skill**: small, focused pull requests with a real example output
  in the description are easiest to review.

## Ground rules

- Public content only: no login cookies, no tokens, no bypassing access
  controls. Please never paste cookies or credentials into issues or PRs.
- Zero dependencies: skills should run with a stock Python 3 install.
- Honest limitations: if a platform blocks a route (for example, Weibo
  single-post pages may hit a verification wall), document it instead of
  working around it silently.
- Keep changes small and scoped to one platform per pull request.

## Before you open a pull request

1. Run the skill you changed against a real public URL or hot list.
2. Paste the (trimmed) output into the PR description so reviewers can see
   it works.
3. Update the README if behaviour or limitations changed.

中文说明：欢迎提 issue 报告失效平台、请求新平台，或提交小而专注的修复。
请勿在 issue / PR 中粘贴 Cookie、令牌等登录凭证；本项目只读公开内容、
免登录、零依赖，局限会如实写进 README。
