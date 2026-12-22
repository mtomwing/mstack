# mstack

My stack for agentic engineering. Built for me; take ideas, don't adopt wholesale. Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack); several skills are adapted from it ([license](LICENSE-pstack)).

## Values

- **Start small.** A rule or skill gets in only after the same failure shows up twice.
- **Checks over prose.** If something can enforce a rule, it beats writing the rule down.
- **Prove it.** Done means evidence from the real thing, not a claim.
- **Stay in your project.** Agents read anywhere but change only their own repo.
- **My blanks stay mine.** Agents organize what I say; they don't decide for me unless I hand it off.
- **Plain and short.** Say it once.

## Skills

| Skill | Runs | For |
| --- | --- | --- |
| [`mstack-delegate`](skills/mstack-delegate/SKILL.md) | auto | Staying in your project; when and how to delegate |
| [`mstack-attribution`](skills/mstack-attribution/SKILL.md) | auto | Marking agent-written text that leaves the session |
| [`prove-it-works`](skills/prove-it-works/SKILL.md) | auto | Verifying against the real artifact before saying done |
| [`fix-root-causes`](skills/fix-root-causes/SKILL.md) | auto | Fixing where things first went wrong |
| [`bug-fix`](skills/bug-fix/SKILL.md) | auto | Reproduce, find the cause, fix, prove |
| [`distill`](skills/distill/SKILL.md) | auto or `/distill` | Turning a brain dump into a plan without filling blanks |
| [`correct`](skills/correct/SKILL.md) | `/correct` | Turning repeated agent mistakes into checks |
| [`mstack-engineering`](skills/mstack-engineering/SKILL.md) | auto | My engineering principles |

Settings live in [profiles/default.md](profiles/default.md). Install by linking each `skills/<name>` into `~/.claude/skills/` and `~/.agents/skills/`.
