# Codex <-> Claude Skill Mapping Notes

## Codex to Claude

- `SKILL.md` frontmatter (`name`, `description`) -> `CLAUDE.md` title + description section
- `SKILL.md` body -> `CLAUDE.md` instructions section
- `scripts/`, `references/`, `assets/` -> copied as-is

## Claude to Codex

- `CLAUDE.md` title -> Codex `name` (normalized)
- `CLAUDE.md` description section -> Codex `description`
- `CLAUDE.md` instructions section -> Codex `SKILL.md` body
- Generate minimal `agents/openai.yaml`
- `scripts/`, `references/`, `assets/` -> copied as-is

## Limitations

- Platform-specific behaviors are not fully semantically portable.
- Trigger quality depends on description quality after conversion.
- Manual review is recommended after each conversion.
