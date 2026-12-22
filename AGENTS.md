# AGENTS.md

Conventions for agents working on mstack. Read [README.md](README.md) first.

This repo uses mstack on itself: invoke the `mstack-delegate` skill ([skills/mstack-delegate/SKILL.md](skills/mstack-delegate/SKILL.md)) before delegating. Skills load from a global install that links `~/.claude/skills/<name>` and `~/.agents/skills/<name>` to `skills/<name>` here.

## Changes

- Add a skill, rule or principle only after the same failure has shown up twice. Cite both threads or commits in the commit body.
- Prefer a check or script over prose when one can enforce the rule.
- Don't add, remove or reword a principle without my explicit approval. Propose it instead.
- Parts copied from pstack are adapted to T3 Code and Claude Code. The README credits pstack once; no per-skill credit lines.

## Skills

- One skill per directory: `skills/<name>/SKILL.md`.
- Prefix `mstack-` when a skill depends on mstack (its profile or entrypoint). General-purpose skills get no prefix.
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
