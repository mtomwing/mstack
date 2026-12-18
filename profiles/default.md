# Profile: default

Environment-specific settings. Skills read this; a fork for another environment edits this file.

## Stakes

Low. I'm the product owner: I care about outcomes and core principles, not every implementation detail.

## Harness

- Default: Claude (`claudeAgent`).
- Alternate: GitHub Copilot (`acpRegistry_github_copilot`).

## Model tiers

Values are T3 `target` fields. The alternate is a different model family, for reviews and second opinions.

| Tier | Default | Alternate |
| --- | --- | --- |
| Strong | `claudeAgent` / `claude-opus-5-5`, `effort: medium` | `acpRegistry_github_copilot` / `gemini-4-neon`, `reasoning_effort: medium` |
| Worker | `claudeAgent` / `claude-sonnet-5-5`, `effort: high` | `acpRegistry_github_copilot` / `gpt-6-luna`, `reasoning_effort: high` |
| Cheap | `claudeAgent` / `claude-haiku-5-5`, `effort: medium` | `acpRegistry_github_copilot` / `gpt-6-luna`, `reasoning_effort: low` |

## Repos

Clone `<repo>` to `~/dev/<repo>`.
