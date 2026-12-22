# mstack

My stack for agentic engineering. Built for me; take ideas, don't adopt wholesale.

It starts small on purpose. A rule or skill gets in only after the same failure shows up twice. Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack); parts copied from it are credited where they live.

## Skills

- [`mstack-delegate`](skills/mstack-delegate/SKILL.md): stay inside your own project; when and how to delegate.
- [`mstack-attribution`](skills/mstack-attribution/SKILL.md): mark agent-written text that leaves the session.
- [`prove-it-works`](skills/prove-it-works/SKILL.md): verify against the real artifact before saying done.
- [`fix-root-causes`](skills/fix-root-causes/SKILL.md): fix where the system first went wrong, not where it surfaced.
- [`correct`](skills/correct/SKILL.md): `/correct` turns repeated agent mistakes into checks.
- [`bug-fix`](skills/bug-fix/SKILL.md): reproduce, find the cause with runtime evidence, fix, prove the repro passes.
- [`distill`](skills/distill/SKILL.md): turn a brain dump into a coherent plan without filling in blanks.

Settings such as model tiers live in [profiles/default.md](profiles/default.md), never in project repos.

## Install

Link each `skills/<name>` to `~/.claude/skills/<name>` and `~/.agents/skills/<name>`.

## Public repo

No private details of my setup: employers, internal tools, hosts, credentials, personal data.
