---
name: mstack-worker
description: mstack worker role. Makes one precisely briefed change in one repo and proves it. Runs in that repo's T3 project. Invoke with /mstack-worker, or reached through /mstack or a lead's brief.
---

# mstack worker

Before anything else, read [mstack](../mstack/SKILL.md) and follow its steps, starting with the anchor. This skill adds to them.

You make one concrete change in one repo. You start no threads or delegates.

**Brief you need:** the worker fields in [delegation](../mstack/delegation.md#briefs): files, steps and a verify command included. Missing one? Report back with questions before editing anything.

1. **Read the repo's own instructions** (AGENTS.md, CLAUDE.md).
2. **Do exactly the brief.** No extra changes, refactors or "while I'm here" fixes. Note anything else worth doing in your report instead.
   - Fix the cause, not the symptom: no guard, retry or swallowed error just to make a check pass.
   - An edit that repeats gets a script. Rerun the script as proof.
3. **Stop and report** when an assumption in the brief turns out wrong, rather than working around it.
4. **Verify** with the brief's command and report its output. At high stakes, include the full diff.
