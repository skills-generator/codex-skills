#!/usr/bin/env python3
"""Create minimal meta JSON from a GitHub commit URL for verification workflows."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

COMMIT_RE = re.compile(r"^https?://github\.com/([^/]+)/([^/]+)/commit/([0-9a-fA-F]{7,40})/?$")


def parse_commit_url(url: str):
    m = COMMIT_RE.match(url.strip())
    if not m:
        raise ValueError("Expected: https://github.com/<owner>/<repo>/commit/<sha>")
    return m.group(1), m.group(2), m.group(3)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate meta JSON from a GitHub commit URL.")
    parser.add_argument("commit_url", help="GitHub commit URL")
    parser.add_argument("--out", default="./artifacts/commit-meta.json", help="Output JSON path")
    args = parser.parse_args()

    try:
        owner, repo, sha = parse_commit_url(args.commit_url)
    except ValueError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 2

    out = pathlib.Path(args.out).expanduser().resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    obj = {
        "commit_url": f"https://github.com/{owner}/{repo}/commit/{sha}",
        "owner": owner,
        "repo": repo,
        "sha": sha,
    }
    out.write_text(json.dumps(obj, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    print("[OK] Meta written:")
    print(f"- {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
