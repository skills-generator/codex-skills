#!/usr/bin/env python3
"""Convert a Codex skill directory into a Claude-style skill folder."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
from datetime import datetime, timezone


def parse_codex_skill(skill_md: pathlib.Path) -> tuple[str, str, str]:
    text = skill_md.read_text(encoding="utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.DOTALL)
    if not m:
        return skill_md.parent.name, "Converted from Codex skill (frontmatter not found).", text

    frontmatter, body = m.group(1), m.group(2).lstrip("\n")
    name = skill_md.parent.name
    desc = "Converted from Codex skill."
    for line in frontmatter.splitlines():
        if line.startswith("name:"):
            name = line.split(":", 1)[1].strip()
        elif line.startswith("description:"):
            desc = line.split(":", 1)[1].strip()
    return name, desc, body


def copy_if_exists(src: pathlib.Path, dst: pathlib.Path, rel: str, copied: list[str]) -> None:
    s = src / rel
    if s.exists():
        d = dst / rel
        if s.is_dir():
            shutil.copytree(s, d, dirs_exist_ok=True)
        else:
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(s, d)
        copied.append(rel)


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert Codex skill to Claude-style folder.")
    parser.add_argument("--input", required=True, help="Path to Codex skill directory")
    parser.add_argument("--output", required=True, help="Output directory for converted Claude skill")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite output if exists")
    args = parser.parse_args()

    src = pathlib.Path(args.input).expanduser().resolve()
    out = pathlib.Path(args.output).expanduser().resolve()
    skill_md = src / "SKILL.md"

    if not skill_md.exists():
        raise SystemExit(f"[ERROR] Missing SKILL.md in {src}")

    if out.exists() and not args.overwrite:
        raise SystemExit(f"[ERROR] Output exists: {out} (use --overwrite)")

    out.mkdir(parents=True, exist_ok=True)

    name, description, body = parse_codex_skill(skill_md)

    claude_md = out / "CLAUDE.md"
    claude_md.write_text(
        "# " + name + "\n\n"
        + "## Description\n\n"
        + description
        + "\n\n"
        + "## Instructions\n\n"
        + body
        + "\n",
        encoding="utf-8",
    )

    copied: list[str] = ["CLAUDE.md"]
    copy_if_exists(src, out, "scripts", copied)
    copy_if_exists(src, out, "references", copied)
    copy_if_exists(src, out, "assets", copied)

    report = {
        "direction": "codex_to_claude",
        "source": str(src),
        "output": str(out),
        "name": name,
        "description": description,
        "copied": copied,
        "assumptions": [
            "Claude-style output uses CLAUDE.md as the primary instruction file.",
            "Scripts/references/assets are copied as-is when present.",
        ],
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    (out / "conversion-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")

    print("[OK] Converted Codex skill -> Claude-style folder")
    print(f"- output: {out}")
    print(f"- instructions: {claude_md}")
    print(f"- report: {out / 'conversion-report.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
