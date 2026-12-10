# Changelog

## 0.2.0 — 2026-12-10

- **MCP server mode**: `cn-reader mcp` runs a Model Context Protocol
  server on stdio (protocol 2024-11-05, standard library only) with 11
  tools covering every platform. Works with Claude Desktop, Cursor and
  other MCP clients via `uvx cn-reader mcp`.
- **Three new platforms**, all verified against live public endpoints:
  - V2EX (`cn-reader v2ex hot/latest`) — hot and latest topics.
  - Baidu (`cn-reader baidu hot`) — realtime hot-search chart.
  - Toutiao (`cn-reader toutiao hot`) — hot board with heat values.
- README rewritten (English + Chinese): MCP setup, platform/tool table,
  real captured output.

## 0.1.0 — 2026-12-10

- First PyPI release. CLI + agent skills for X, Weibo, Bilibili, Tieba
  and Zhihu; zero dependencies, no login, no API keys.
