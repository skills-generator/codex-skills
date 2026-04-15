# codex-skills

Curated Codex skills for security research and workflow automation.

[Contributing](CONTRIBUTING.md) | [License](LICENSE)

## Overview

This repository is a multi-skill collection for Codex.
Each skill lives under `skills/<skill-name>/` and is self-contained.

## Repository Layout

```text
.
├── skills/
│   ├── vuln-poc-generate/
│   │   ├── SKILL.md
│   │   ├── README.md
│   │   ├── README.zh-CN.md
│   │   ├── agents/openai.yaml
│   │   ├── references/
│   │   └── scripts/
│   └── poc-repro-verify/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       └── scripts/
│   └── memory-assistant/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       └── scripts/
│   └── skill-interop-converter/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       └── scripts/
├── CONTRIBUTING.md
└── LICENSE
```

## Skills Index

### `vuln-poc-generate`

Generate and validate vulnerability PoCs from GitHub fix commit URLs.

- English docs: [skills/vuln-poc-generate/README.md](skills/vuln-poc-generate/README.md)
- 中文文档: [skills/vuln-poc-generate/README.zh-CN.md](skills/vuln-poc-generate/README.zh-CN.md)
- Core definition: [skills/vuln-poc-generate/SKILL.md](skills/vuln-poc-generate/SKILL.md)

### `poc-repro-verify`

Run real vulnerable-vs-patched PoC reproduction checks with explicit verdict modes and machine-readable reports.

- Core definition: [skills/poc-repro-verify/SKILL.md](skills/poc-repro-verify/SKILL.md)
- Verification script: [skills/poc-repro-verify/scripts/verify_repro.py](skills/poc-repro-verify/scripts/verify_repro.py)

### `memory-assistant`

Capture, search, and recall durable project memory through a structured markdown log.

- Core definition: [skills/memory-assistant/SKILL.md](skills/memory-assistant/SKILL.md)
- Add memory: [skills/memory-assistant/scripts/add_memory.py](skills/memory-assistant/scripts/add_memory.py)
- Search memory: [skills/memory-assistant/scripts/search_memory.py](skills/memory-assistant/scripts/search_memory.py)

### `skill-interop-converter`

Convert skill folders between Codex and Claude-style layouts with mapping notes and conversion reports.

- Core definition: [skills/skill-interop-converter/SKILL.md](skills/skill-interop-converter/SKILL.md)
- Codex -> Claude: [skills/skill-interop-converter/scripts/codex_to_claude.py](skills/skill-interop-converter/scripts/codex_to_claude.py)
- Claude -> Codex: [skills/skill-interop-converter/scripts/claude_to_codex.py](skills/skill-interop-converter/scripts/claude_to_codex.py)

## Quick Start

```bash
# 1) Enter skill folder
cd skills/vuln-poc-generate

# 2) Fetch and analyze commit artifacts
python3 scripts/fetch_commit_diff.py <commit_url> --out-dir ./artifacts --prefix commit
python3 scripts/analyze_patch.py ./artifacts/commit-<sha>.diff

# 3) Generate PoC outline
python3 scripts/generate_poc_outline.py \
  --meta ./artifacts/commit-<sha>.json \
  --analysis ./artifacts/commit-<sha>.diff.analysis.json \
  --poc-lang auto

# 4) Verify vulnerable vs patched behavior
python3 scripts/verify_repro.py \
  --meta ./artifacts/commit-<sha>.json \
  --check-cmd "<your-check-command>" \
  --verdict-mode different_exit_codes
```

## Add New Skills

1. Create a new folder under `skills/<your-skill-name>/`
2. Add `SKILL.md` and optional `scripts/`, `references/`, `agents/`
3. Add a short entry in this README under `Skills Index`
4. Keep docs bilingual when possible

## Safety

Use these skills only in local/disposable and authorized environments.
Do not target production or unauthorized third-party systems.
