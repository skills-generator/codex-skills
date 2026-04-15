#!/usr/bin/env python3
"""Search memory markdown entries by keyword."""

from __future__ import annotations

import argparse
import pathlib
import re
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description="Search memory entries with regex or plain keywords.")
    parser.add_argument("query", help="Query text or regex")
    parser.add_argument("--file", default="./references/memory.md", help="Memory markdown path")
    parser.add_argument("--max", type=int, default=20, help="Max matched lines")
    parser.add_argument("--ignore-case", action="store_true", help="Case-insensitive search")
    args = parser.parse_args()

    p = pathlib.Path(args.file).expanduser().resolve()
    if not p.exists():
        print(f"[ERROR] Memory file not found: {p}", file=sys.stderr)
        return 2

    flags = re.IGNORECASE if args.ignore_case else 0
    pattern = re.compile(args.query, flags)

    lines = p.read_text(encoding="utf-8", errors="replace").splitlines()
    hits = []
    for i, line in enumerate(lines, start=1):
        if pattern.search(line):
            hits.append((i, line))
            if len(hits) >= args.max:
                break

    if not hits:
        print("[OK] No matches")
        return 0

    print(f"[OK] Matches in {p}")
    for ln, text in hits:
        print(f"{ln}: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
