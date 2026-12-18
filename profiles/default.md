# Profile: default

Environment-specific settings. Skills read this; a fork for another environment edits this file.

## Harness

- Default: Claude (`claudeAgent`).
- Alternate: GitHub Copilot (`acpRegistry_github_copilot`). Use it for a different model family, e.g. reviews.

## Model tiers

First entry is the default. The second is a different family, for reviews and second opinions. Values are T3 `target` fields.

| Tier | Default | Alternate |
| --- | --- | --- |
| Strong | `claudeAgent` / `claude-opus-5-5`, `effort: medium` | `acpRegistry_github_copilot` / `gemini-4-neon`, `reasoning_effort: medium` |
| Worker | `claudeAgent` / `claude-sonnet-5-5`, `effort: high` | `acpRegistry_github_copilot` / `gpt-6-luna`, `reasoning_effort: high` |
| Cheap | `claudeAgent` / `claude-haiku-5-5`, `effort: medium` | `acpRegistry_github_copilot` / `gpt-6-luna`, `reasoning_effort: low` |

## Repos

- Clone root: `~/dev`. Clone `<repo>` to `~/dev/<repo>`.
