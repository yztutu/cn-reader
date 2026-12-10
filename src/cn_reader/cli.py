"""Unified command-line entry point for cn-reader.

The platform implementations remain in their original skill folders in the
repository and are mapped into this package by Hatchling at build time.
"""

from __future__ import annotations

import sys
from importlib import import_module

PLATFORMS = {
    "x": "cn_reader.read_x",
    "weibo": "cn_reader.read_weibo",
    "bilibili": "cn_reader.read_bilibili",
    "tieba": "cn_reader.read_tieba",
    "zhihu": "cn_reader.read_zhihu",
}

USAGE = """usage: cn-reader <platform> [platform arguments]
       cn-reader skills
       cn-reader --version

Read public content from Chinese platforms without login or API keys.

platforms:
  x         read a public X post or long-form article
  weibo     read the Weibo hot-search chart (single posts are limited)
  bilibili  read Bilibili video info, comments, popular chart, or search
  tieba     read a Tieba thread or forum thread list
  zhihu     read the Zhihu hot list
  skills    print the installed SKILL.md directory

Run `cn-reader <platform> --help` for platform-specific options.
"""


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)

    if not args or args[0] in {"-h", "--help", "help"}:
        print(USAGE, end="")
        return 0

    if args[0] in {"-V", "--version", "version"}:
        from cn_reader import __version__

        print(f"cn-reader {__version__}")
        return 0

    platform = args.pop(0)

    if platform == "skills":
        from importlib.resources import files

        print(files("cn_reader").joinpath("skills"))
        return 0

    module_name = PLATFORMS.get(platform)
    if module_name is None:
        print(f"error: unknown platform: {platform}", file=sys.stderr)
        print(USAGE, end="", file=sys.stderr)
        return 2

    module = import_module(module_name)
    return int(module.main(args))


if __name__ == "__main__":
    raise SystemExit(main())
