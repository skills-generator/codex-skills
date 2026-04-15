#!/usr/bin/env python3
"""Append structured memory entries to a markdown memory log."""

from __future__ import annotations

import argparse
import pathlib
from datetime import datetime


def main() -> int:
    parser = argparse.ArgumentParser(description="Add a memory entry to a markdown file.")
    parser.add_argument("--file", default="./references/memory.md", help="Target memory markdown path")
    parser.add_argument("--title", required=True, help="Short memory title")
    parser.add_argument("--note", required=True, help="Memory details")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    parser.add_argument("--source", default="", help="Optional source/context marker")
    args = parser.parse_args()

    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    tags_line = f"[{', '.join(tags)}]" if tags else "[untagged]"
    source_line = f" | source: {args.source.strip()}" if args.source.strip() else ""

    entry = (
        f"\n## {ts} - {args.title.strip()}\n"
        f"- tags: {tags_line}{source_line}\n"
        f"- note: {args.note.strip()}\n"
    )

    out = pathlib.Path(args.file).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    if not out.exists():
        out.write_text("# Memory Log\n", encoding="utf-8")
    with out.open("a", encoding="utf-8") as f:
        f.write(entry)

    print("[OK] Memory added")
    print(f"- file: {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
