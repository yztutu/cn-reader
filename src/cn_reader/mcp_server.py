"""MCP server mode for cn-reader (stdio, JSON-RPC 2.0).

Run with ``cn-reader mcp``. Implements the Model Context Protocol
(2024-11-05) over newline-delimited JSON on stdin/stdout, using only
the Python standard library. Each tool wraps one platform reader and
returns its text output.
"""

from __future__ import annotations

import contextlib
import io
import json
import sys
from importlib import import_module

PROTOCOL_VERSION = "2024-11-05"


def _limit(args, default):
    try:
        return max(1, min(int(args.get("limit", default)), 100))
    except (TypeError, ValueError):
        return default


# name -> (module, argv builder, description, inputSchema)
TOOLS = {
    "read_x_post": (
        "cn_reader.read_x",
        lambda a: [str(a["url"])],
        "Read a public X (Twitter) post or long-form article by URL. "
        "No login needed. Returns author, text and engagement counts.",
        {
            "type": "object",
            "properties": {
                "url": {
                    "type": "string",
                    "description": "Post URL, e.g. https://x.com/jack/status/20",
                }
            },
            "required": ["url"],
        },
    ),
    "weibo_hot_search": (
        "cn_reader.read_weibo",
        lambda a: ["hot", "--limit", str(_limit(a, 20))],
        "Read the Weibo hot-search chart (微博热搜榜): what China is "
        "talking about right now, ranked with heat values.",
        {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "How many entries (default 20)"}
            },
        },
    ),
    "bilibili_video": (
        "cn_reader.read_bilibili",
        lambda a: ["video", str(a["ref"])],
        "Read Bilibili video details (title, uploader, stats, description) "
        "by BV id or video URL.",
        {
            "type": "object",
            "properties": {
                "ref": {"type": "string", "description": "BV id or bilibili.com video URL"}
            },
            "required": ["ref"],
        },
    ),
    "bilibili_search": (
        "cn_reader.read_bilibili",
        lambda a: ["search", str(a["keyword"]), "--limit", str(_limit(a, 10))],
        "Search Bilibili videos by keyword.",
        {
            "type": "object",
            "properties": {
                "keyword": {"type": "string", "description": "Search keyword"},
                "limit": {"type": "integer", "description": "How many results (default 10)"},
            },
            "required": ["keyword"],
        },
    ),
    "bilibili_popular": (
        "cn_reader.read_bilibili",
        lambda a: ["popular", "--limit", str(_limit(a, 10))],
        "Read Bilibili's popular-videos chart right now.",
        {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "How many entries (default 10)"}
            },
        },
    ),
    "tieba_thread": (
        "cn_reader.read_tieba",
        lambda a: ["thread", str(a["ref"]), "--limit", str(_limit(a, 10))],
        "Read a Baidu Tieba thread (posts and replies) by thread id or URL.",
        {
            "type": "object",
            "properties": {
                "ref": {"type": "string", "description": "Thread id or tieba.baidu.com URL"},
                "limit": {"type": "integer", "description": "Max posts (default 10)"},
            },
            "required": ["ref"],
        },
    ),
    "tieba_forum": (
        "cn_reader.read_tieba",
        lambda a: ["forum", str(a["name"]), "--limit", str(_limit(a, 15))],
        "List the current threads of a Baidu Tieba forum by forum name.",
        {
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Forum name, e.g. python"},
                "limit": {"type": "integer", "description": "How many threads (default 15)"},
            },
            "required": ["name"],
        },
    ),
    "zhihu_hot": (
        "cn_reader.read_zhihu",
        lambda a: ["hot", "--limit", str(_limit(a, 20))],
        "Read the Zhihu hot list (知乎热榜): the top questions being "
        "discussed in China right now, with heat values.",
        {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "How many entries (default 20)"}
            },
        },
    ),
    "v2ex_hot": (
        "cn_reader.read_v2ex",
        lambda a: ["hot", "--limit", str(_limit(a, 10))],
        "Read V2EX hot topics: what Chinese developers and tech workers "
        "are discussing today.",
        {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "How many topics (default 10)"}
            },
        },
    ),
    "baidu_hot": (
        "cn_reader.read_baidu",
        lambda a: ["hot", "--limit", str(_limit(a, 20))],
        "Read the Baidu hot-search chart (百度热搜): what China is "
        "searching for right now.",
        {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "How many entries (default 20)"}
            },
        },
    ),
    "toutiao_hot": (
        "cn_reader.read_toutiao",
        lambda a: ["hot", "--limit", str(_limit(a, 20))],
        "Read the Toutiao hot board (今日头条热榜): the most-read news "
        "topics in China right now, with heat values.",
        {
            "type": "object",
            "properties": {
                "limit": {"type": "integer", "description": "How many entries (default 20)"}
            },
        },
    ),
}


def _run_tool(name, arguments):
    module_name, build_argv, _desc, _schema = TOOLS[name]
    module = import_module(module_name)
    out, err = io.StringIO(), io.StringIO()
    try:
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = module.main(build_argv(arguments or {}))
    except SystemExit as exc:  # argparse errors / --help paths
        rc = exc.code if isinstance(exc.code, int) else 1
    text = out.getvalue().strip()
    if rc != 0 or not text:
        message = err.getvalue().strip() or text or f"{name} failed (exit {rc})"
        return {"content": [{"type": "text", "text": message}], "isError": True}
    return {"content": [{"type": "text", "text": text}], "isError": False}


def _handle(request):
    method = request.get("method", "")
    req_id = request.get("id")
    params = request.get("params") or {}

    if method == "initialize":
        from cn_reader import __version__

        result = {
            "protocolVersion": PROTOCOL_VERSION,
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "cn-reader", "version": __version__},
        }
    elif method == "ping":
        result = {}
    elif method == "tools/list":
        result = {
            "tools": [
                {"name": name, "description": desc, "inputSchema": schema}
                for name, (_mod, _argv, desc, schema) in TOOLS.items()
            ]
        }
    elif method == "tools/call":
        name = params.get("name", "")
        if name not in TOOLS:
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "error": {"code": -32602, "message": f"unknown tool: {name}"},
            }
        try:
            result = _run_tool(name, params.get("arguments"))
        except Exception as exc:  # never crash the server on a tool error
            result = {
                "content": [{"type": "text", "text": f"error: {exc}"}],
                "isError": True,
            }
    elif req_id is None:
        return None  # notification we don't handle: stay silent
    else:
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"method not found: {method}"},
        }

    if req_id is None:
        return None
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def main(argv=None):
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
        except json.JSONDecodeError:
            continue
        response = _handle(request)
        if response is not None:
            sys.stdout.write(json.dumps(response, ensure_ascii=False) + "\n")
            sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
