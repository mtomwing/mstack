# mstack

My stack for agentic engineering. Built for me; take ideas, don't adopt wholesale.

Most agentic workflows are pre-AI workflows with agents bolted on. mstack keeps only what earns its place under one of four themes.

## Themes

**1. Contain agent failure modes.** Compensate for what agents are bad at.
- Anchor the goal outside the context window
- Route work to the right model tier automatically
- Cheaper model, more specific brief
- Review with a different model, in bounded rounds
- Simplest thing that works
- Step back instead of pushing through
- Fix the cause, not the symptom
- Verify before building on it; label what you didn't
- Script what repeats or must be rerun
- Disagree when you do
- Encode lessons in structure, not prose
- Write plainly, say it once
- Context is a budget

**2. Intentional friction.** Checkpoints I choose so I can still understand and steer the work.
- Every checkpoint names what it protects
- Only planned checkpoints stop work
- Friction scales with stakes
- Autonomy widens only by explicit grant
- Review intent before work, proof after
- Never hand me a check an agent could run
- Irreversible and outward-facing actions are gated
- Checkpoints can move to agents; my understanding can't
- Workplace process is a profile, not a principle

**3. Growing autonomy.** Each task should need me less than the last.
- Treat my interventions as bugs
- Agents propose autonomy; I grant it
- Grants that keep coming back become defaults
- Agents check their own work
- Run unattended

**4. Engineering principles.** How software gets built. *(Seed list.)*
- Data shape first
- Deep modules, lean interfaces
- Parse at the boundary, trust types inside
- Short feedback loops
- Code an agent can reason about locally
- Test behavior, not implementation
- Operations converge when rerun
- Redesign when an assumption changes; don't bolt on
- Delete over add

The details live in the skills that enforce them, not here.

## Measures

Tracked from transcripts and git. Details live in [mstack-improve](skills/mstack-improve/SKILL.md).

- **Failure modes:** false-done rate, unproven claims, drift corrections, strong-tier token share, context summarizations per task
- **Friction:** unplanned interventions, checkpoint yield
- **Autonomy:** my messages per task over time, unattended run length, grants promoted to defaults
- **mstack itself:** manual skill invocations besides `/mstack`, entrypoint size, report length

## How it fits together

- **One entrypoint.** I start large work with `/mstack`. It loads these principles and routes to every other skill, so I never invoke those myself. Managers seed it into every delegate.
- **Roles.** A director holds the intent across repos, a lead owns one repo's plan, a worker makes one precise change. Roles split context and cost, not rank.
- **Self-improvement.** A skill mines agent transcripts and proposes changes to mstack for my review.
- **Profiles.** Stakes, friction, model tiers and workplace rules live in a profile or the agent's instructions, never in project repos.
- **T3 Code first.** Skills name T3 tools directly, with a generic fallback where cheap.

```
skills/     # entrypoint + skills
profiles/   # per-environment overlays
personas/   # root AGENTS.md files per agent role (later)
```

## Public repo

No private details of my setup: employers, internal tools, hosts, credentials, personal data.
