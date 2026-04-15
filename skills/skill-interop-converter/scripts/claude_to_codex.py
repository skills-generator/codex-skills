#!/usr/bin/env python3
"""Convert a Claude-style skill folder into a Codex skill directory."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
from datetime import datetime, timezone


def normalize_name(name: str) -> str:
    s = name.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s or "converted-skill"


def parse_claude_md(path: pathlib.Path) -> tuple[str, str, str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()

    title = "converted-skill"
    for ln in lines:
        if ln.startswith("# "):
            title = ln[2:].strip()
            break

    description = "Converted from Claude-style skill."
    m_desc = re.search(r"##\s*Description\s*(.+?)(\n##\s|\Z)", text, re.DOTALL | re.IGNORECASE)
    if m_desc:
        description = " ".join(m_desc.group(1).strip().split())

    m_instr = re.search(r"##\s*Instructions\s*(.+)$", text, re.DOTALL | re.IGNORECASE)
    body = m_instr.group(1).strip() if m_instr else text

    return title, description, body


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


def build_openai_yaml(display_name: str, short_desc: str, default_prompt: str) -> str:
    return (
        "interface:\n"
        f"  display_name: \"{display_name}\"\n"
        f"  short_description: \"{short_desc}\"\n"
        f"  default_prompt: \"{default_prompt}\"\n"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert Claude-style skill to Codex skill directory.")
    parser.add_argument("--input", required=True, help="Path to Claude-style skill directory")
    parser.add_argument("--output", required=True, help="Output directory for Codex skill")
    parser.add_argument("--name", default="", help="Optional codex skill name override")
    parser.add_argument("--description", default="", help="Optional description override")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite output if exists")
    args = parser.parse_args()

    src = pathlib.Path(args.input).expanduser().resolve()
    out = pathlib.Path(args.output).expanduser().resolve()
    claude_md = src / "CLAUDE.md"

    if not claude_md.exists():
        raise SystemExit(f"[ERROR] Missing CLAUDE.md in {src}")

    if out.exists() and not args.overwrite:
        raise SystemExit(f"[ERROR] Output exists: {out} (use --overwrite)")

    out.mkdir(parents=True, exist_ok=True)

    title, auto_desc, body = parse_claude_md(claude_md)
    codex_name = normalize_name(args.name or title)
    codex_desc = args.description.strip() or auto_desc

    skill_md = out / "SKILL.md"
    skill_md.write_text(
        "---\n"
        f"name: {codex_name}\n"
        f"description: {codex_desc}\n"
        "---\n\n"
        + body
        + "\n",
        encoding="utf-8",
    )

    agents = out / "agents"
    agents.mkdir(parents=True, exist_ok=True)
    (agents / "openai.yaml").write_text(
        build_openai_yaml(
            display_name=title,
            short_desc=(codex_desc[:61] + "...") if len(codex_desc) > 64 else codex_desc,
            default_prompt="Use this converted skill and follow SKILL.md instructions.",
        ),
        encoding="utf-8",
    )

    copied: list[str] = ["SKILL.md", "agents/openai.yaml"]
    copy_if_exists(src, out, "scripts", copied)
    copy_if_exists(src, out, "references", copied)
    copy_if_exists(src, out, "assets", copied)

    report = {
        "direction": "claude_to_codex",
        "source": str(src),
        "output": str(out),
        "name": codex_name,
        "description": codex_desc,
        "copied": copied,
        "assumptions": [
            "Codex output requires SKILL.md with name/description frontmatter.",
            "A minimal agents/openai.yaml is generated for UI metadata.",
        ],
        "generated_at": datetime.now(timezone.utc).isoformat(),
    }
    (out / "conversion-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")

    print("[OK] Converted Claude-style folder -> Codex skill")
    print(f"- output: {out}")
    print(f"- instructions: {skill_md}")
    print(f"- report: {out / 'conversion-report.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
