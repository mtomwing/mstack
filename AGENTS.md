# AGENTS.md

Conventions for agents working on mstack. Read [README.md](README.md) first.

This repo uses mstack on itself: invoke the `mstack` skill ([skills/mstack/SKILL.md](skills/mstack/SKILL.md)) at the start of every task. Skills load from a global install that links `~/.claude/skills/<name>` and `~/.agents/skills/<name>` to `skills/<name>` here.

## Changes

- Every change serves one of the three themes. If you can't name which, don't make it.
- Don't add, remove or reword a principle in README.md without my explicit approval. Propose it instead.
- DRY: a principle's detail lives in the one skill that enforces it. README.md keeps headlines only.

## Skills

- One skill per directory: `skills/<name>/SKILL.md`.
- Prefix `mstack-` when a skill depends on mstack (its principles, profile or entrypoint). General-purpose skills get no prefix.
- Name T3 Code tools directly. Add a generic fallback only where it's cheap.
- Keep skills small. Move rarely needed detail into reference files the skill loads on demand.

## Writing

- Plain and short. No filler, hedging, restating or cheerleading.
- Say it once. Link to the source instead of repeating it.

## Git

- Conventional commits (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`).
- Atomic: one logical change per commit.
- Commit directly to `main` while the core is in flux. No branches or PRs.

## Public repo

Never commit private details: employers, internal tools, hostnames, credentials, personal data, or anything copied from transcripts without scrubbing.
