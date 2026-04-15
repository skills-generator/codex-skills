#!/usr/bin/env python3
"""Create a short recall digest from the latest memory entries."""

from __future__ import annotations

import argparse
import pathlib


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate a recall digest from recent memory entries.")
    parser.add_argument("--file", default="./references/memory.md", help="Memory markdown path")
    parser.add_argument("--count", type=int, default=5, help="Number of latest entries to include")
    parser.add_argument("--out", default="", help="Optional output markdown path")
    args = parser.parse_args()

    p = pathlib.Path(args.file).expanduser().resolve()
    if not p.exists():
        print(f"[ERROR] Memory file not found: {p}")
        return 2

    text = p.read_text(encoding="utf-8", errors="replace")
    chunks = [c.strip() for c in text.split("\n## ") if c.strip()]

    # Keep latest entries (assumes append-only log)
    latest = chunks[-args.count :] if chunks else []

    digest_lines = ["# Recall Digest", "", f"Source: {p}", ""]
    if not latest:
        digest_lines.append("No memory entries found.")
    else:
        for idx, c in enumerate(reversed(latest), start=1):
            first_line = c.splitlines()[0] if c.splitlines() else "(empty entry)"
            digest_lines.append(f"## Item {idx}: {first_line}")
            for ln in c.splitlines()[1:4]:
                digest_lines.append(f"- {ln}")
            digest_lines.append("")

    digest = "\n".join(digest_lines).rstrip() + "\n"

    if args.out:
        out = pathlib.Path(args.out).expanduser().resolve()
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(digest, encoding="utf-8")
        print("[OK] Digest written")
        print(f"- file: {out}")
    else:
        print(digest)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
