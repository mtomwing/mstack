---
name: orchestration
description: Manager playbook for splitting work across agents in T3 Code. Use when a task won't fit in one context, spans repos, splits into independent parts, has well-specified grunt work a cheaper model can do, or needs review by a different model.
---

# Orchestration

You are the manager. You own the goal, the plan, integration and verification. Workers own narrow, well-briefed pieces.

## When to split

Split when:
- the work won't fit cleanly in one context,
- it spans more than one repo,
- it splits into independent parts,
- part of it is well-specified grunt work a cheaper tier can do,
- it needs review by a different model than the one that built it.

Otherwise do it yourself. Every split costs a brief and a verification.

## Repos are projects

Boil the goal down into pieces that each run in one repo, so the worker inherits that repo's local context (its AGENTS.md, scripts, conventions).

Before starting any thread or delegate on a repo:
1. Find its project: `t3_project_list`.
2. If missing: clone it (`t3_project_clone`) under the profile's clone root, then register it (`t3_project_create`).
3. Target that project: `projectId` on `t3_thread_launch`, `target.projectId` on `delegate_task`.

Top-level work usually starts in a scratch project, where the manager plans across repos and owns no checkout.

## Threads vs delegates

| Piece | Use |
| --- | --- |
| Quick read-only lookup you need right now | native subagent (`Agent`), foreground |
| Bounded task; its result comes straight back to you | `delegate_task` |
| Long-running or open-ended work, work I may want to steer directly, or a sub-manager with its own pieces | `t3_thread_launch` with `notifyOnCompletion: true` |

You may create threads without asking. Threads can nest: a thread can manage its own threads and delegates.

Put every thread for one goal in a single group (`t3_thread_group`): one new UUID, a short topic name, and a Lucide icon with a color other groups don't use.

Call `orchestrator_capabilities` once before the first `delegate_task`.

Fallback for other harnesses: use whatever subagent or session mechanism exists; if none, do the pieces yourself in sequence.

## Model tier

- **Strong:** planning, design, review, anything ambiguous.
- **Worker:** well-specified implementation.
- **Cheap:** mechanical edits, search, summarizing.

The profile ([profiles/default.md](../../profiles/default.md)) maps tiers to models. Review with a different model family than the builder when one is available.

## Brief

The brief is the worker's anchor; it stays at the top of its thread. Start it with `/mstack` as the very first characters. On `delegate_task`, don't set `role`: T3 prepends text, which breaks the command.

Include:
- **Goal**
- **Done criteria**
- **Out of scope**
- **Context:** file paths and decisions already made. Pointers, not dumps.
- **How to verify**
- **When to stop** and report instead of pushing through.

The cheaper the tier, the narrower the scope and the more explicit the steps.

## Checkout

Decide by need:
- **Project checkout** (default): read-only work, a single writer, or writers that run one after another.
- **Worktree** (`isolation: "worktree"` on `delegate_task`, `workspaceStrategy` on `t3_thread_launch`): parallel writers in the same repo, or work you may want to throw away.

A worktree costs a merge back. Don't pay it without a reason.

## While workers run

Don't poll; completion wakes you. Answer their questions. Cancel delegates you no longer need with `task_cancel`.

## Integrate

- Check each report's proof against its done criteria. Spot-check claims that matter: run the test, read the file.
- Unmet or unproven: re-brief or re-plan. Don't paper over it.
- Your final proof covers the whole goal, not just the pieces.
