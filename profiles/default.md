# Profile: default

Environment-specific settings. Skills read this; a fork for another environment edits this file.

## Stakes

Low. I'm the product owner: I care about outcomes and core principles, not every implementation detail.

## Decisions I care about

[mstack-plan](../skills/mstack-plan/SKILL.md) asks me about these and fills in the rest. Agents propose additions; I approve them.

- Problem, done criteria and out of scope
- Changes to principles
- Names and interfaces other people or agents see
- Where a new thing lives and how it's triggered

## Model tiers

The alternate is a different model family. Pass each entry as `target` on `delegate_task` (`providerInstanceId`, `model`, `options`), or as `modelSelection` on `t3_thread_launch` (`instanceId`, `model`, `options`).

| Tier | Default | Alternate |
| --- | --- | --- |
| Strong | `claudeAgent` / `claude-opus-5-5`, `effort: medium` | `acpRegistry_github_copilot` / `gemini-4-neon`, `reasoning_effort: medium` |
| Worker | `claudeAgent` / `claude-sonnet-5-5`, `effort: high` | `acpRegistry_github_copilot` / `gpt-6-luna`, `reasoning_effort: high` |
| Cheap | `claudeAgent` / `claude-haiku-5-5`, `effort: medium` | `acpRegistry_github_copilot` / `gpt-6-luna`, `reasoning_effort: low` |

Reviews: prefer the column the builder didn't use. Same-family review is fine when the task says so.

## Repos

Clone `<repo>` to `~/dev/<repo>`.

## Attribution

Defaults from [mstack-attribution](../skills/mstack-attribution/SKILL.md). List per-surface overrides here.
